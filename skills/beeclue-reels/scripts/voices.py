"""Per-title discovery, estimates, five-second auditions and individual takes."""
import argparse
import base64
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def request(path, payload=None):
    key = next((os.environ[k].strip() for k in ('ELEVEN_LABS_API_KEY','ELEVENLABS_API_KEY')
                if os.environ.get(k,'').strip()), None)
    if not key:
        raise ValueError('Missing ELEVEN_LABS_API_KEY or ELEVENLABS_API_KEY')
    req = urllib.request.Request('https://api.elevenlabs.io'+path,
        data=json.dumps(payload).encode() if payload else None,
        headers={'xi-api-key':key,'Content-Type':'application/json'})
    try:
        with urllib.request.build_opener(NoRedirect).open(req, timeout=45) as response:
            return json.load(response)
    except urllib.error.HTTPError as e:
        raise ValueError(f'Provider HTTP {e.code}. Check access and quota. No retry or fallback.') from None
    except (OSError, ValueError):
        raise ValueError('Provider unavailable. Check usage before retrying.') from None


def discover():
    result, seen, token = [], set(), None
    while True:
        params = {'page_size':100}
        if token is not None:
            params['next_page_token'] = token
        page = request('/v2/voices?'+urllib.parse.urlencode(params))
        for item in page['voices']:
            result.append({k:item.get(k) for k in ('name','voice_id','category','labels','preview_url')})
        if not page.get('has_more'):
            return result
        token = page.get('next_page_token')
        if token is None or token in seen:
            raise ValueError('Incomplete voice list')
        seen.add(token)


def estimate(text, rate, price, remaining):
    if not text.strip() or not math.isfinite(rate) or rate<=0 or (price is not None and
            (price<0 or not math.isfinite(price))) or (remaining is not None and remaining<0):
        raise ValueError('Check text, rates and remaining credits')
    credits = math.ceil(len(text)*rate)
    return dict(characters=len(text), estimated_credits=credits, remaining=remaining,
                within_budget=None if remaining is None else credits<=remaining,
                estimated_cost=None if price is None else round(credits*price/1000,6))


def run(a):
    if a.action=='list' and a.engine=='indicf5':
        from indicf5_local import status
        return status()
    if a.action=='list':
        if a.engine=='kokoro':
            from kokoro_local import catalog
            return catalog()
        return discover()
    text = a.text.read_text() if a.text else ''
    if a.action=='estimate':
        if a.rate is None:
            raise ValueError('Provide verified credits per character via --rate')
        remaining = a.remaining
        if a.account:
            sub = request('/v1/user/subscription')
            remaining = max(0,sub['character_limit']-sub['character_count'])
        return estimate(text,a.rate,a.per_thousand,remaining)
    if not a.reel or not a.voice or not a.role or not a.out or not text.strip():
        raise ValueError('Require reel, role, selected voice, text and new WAV output')
    if a.out.suffix.lower()!='.wav' or a.out.exists() or a.out.with_suffix('.json').exists():
        raise ValueError('Use a fresh .wav and sidecar path')
    if not shutil.which('ffmpeg') or not a.out.parent.is_dir():
        raise ValueError('Check FFmpeg and output directory')
    if a.action in ('take','audition'):
        from editorial import verify
        if not a.spec: raise ValueError('Production takes require --spec and editorial review')
        spec=json.loads(a.spec.read_text())
        verify(spec,a.review or a.spec.with_name('editorial.json'))
        if a.reel!=spec['slug'] or not any(s.get('role','narrator')==a.role and (text.strip()==s.get('line','').strip() or (a.action=='audition' and text.strip() in s.get('line',''))) for s in spec['scenes']):
            raise ValueError('Take must match the reviewed title, role and line')
    if spec.get('speech') and spec['speech']!=a.engine:
        raise ValueError('Provider differs from reviewed brief')
    meta = dict(reel=a.reel, role=a.role, voice=a.voice, action=a.action, engine=a.engine)
    with tempfile.TemporaryDirectory() as folder:
        src = Path(folder)/'source.wav'
        if a.engine=='kokoro':
            if not a.approve_local_once or not a.license_reviewed:
                raise ValueError('Require explicit local approval and model licence review')
            from kokoro_local import speak
            meta.update(language=speak(text,a.voice,src),alignment_required=True)
        elif a.engine=='indicf5':
            from indicf5_local import speak
            speak(a,text,src)
            meta.update(alignment_required=True)
        elif a.engine=='piper':
            model = Path(a.voice).resolve()
            if not a.approve_local_once or not a.license_reviewed:
                raise ValueError('Require manual local override and model licence review')
            if not shutil.which('piper') or model.suffix!='.onnx' or not model.is_file() or not Path(str(model)+'.json').is_file():
                raise ValueError('Install Piper and supply local ONNX model and adjacent .onnx.json')
            subprocess.run(['piper','-m',str(model),'-f',str(src)],input=text.encode(),check=True,timeout=180)
            meta.update(voice=model.name,alignment_required=True)
        else:
            if not re.fullmatch('[A-Za-z0-9_-]+',a.voice) or not a.model or not a.approve_cloud_once:
                raise ValueError('Require selected voice ID, model and explicit cloud approval')
            if a.rate is None or a.max_credits is None or a.remaining is None:
                raise ValueError('Supply rate, remaining allowance and approved credit ceiling')
            quote = estimate(text,a.rate,a.per_thousand,a.remaining)
            if not quote['within_budget'] or quote['estimated_credits']>a.max_credits:
                raise ValueError('Estimate exceeds allowance or approved ceiling')
            if a.action=='audition' and len(text)>120:
                raise ValueError('Use a short audition line up to 120 characters')
            result = request('/v1/text-to-speech/'+a.voice+'/with-timestamps',
                             dict(text=text,model_id=a.model))
            src.write_bytes(base64.b64decode(result['audio_base64'],validate=True))
            meta.update(model=a.model, estimate=quote)
            if a.action=='take':
                meta.update(alignment=result.get('alignment'),alignment_required=not result.get('alignment'))
        cmd = ['ffmpeg','-v','error','-n','-i',str(src)]
        if a.action=='audition':
            cmd += ['-af','apad,atrim=duration=5,afade=t=out:st=4.92:d=0.08']
        wav = Path(folder)/'out.wav'
        subprocess.run(cmd+['-ar','48000','-ac','1',str(wav)],check=True)
        with a.out.open('xb') as dest:
            dest.write(wav.read_bytes())
        with a.out.with_suffix('.json').open('x') as dest:
            json.dump(meta,dest)
    return {'output':str(a.out),'mode':a.action}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['list','estimate','audition','take'])
    p.add_argument('--engine',choices=['elevenlabs','piper','kokoro','indicf5'],required=True)
    for k in ('voice','model','reel','role'):
        p.add_argument('--'+k)
    for k in ('text','out'):
        p.add_argument('--'+k,type=Path)
    for k in ('rate','per-thousand'):
        p.add_argument('--'+k,type=float)
    for k in ('remaining','max-credits'):
        p.add_argument('--'+k,type=int)
    for k in ('account','approve-cloud-once','approve-local-once','license-reviewed'):
        p.add_argument('--'+k,action='store_true')
    p.add_argument('--spec',type=Path)
    p.add_argument('--review',type=Path)
    p.add_argument('--reference-wav',type=Path)
    p.add_argument('--reference-transcript',type=Path)
    p.add_argument('--speaker-consent',action='store_true')
    p.add_argument('--model-code-reviewed',action='store_true')
    a=p.parse_args()
    if a.engine=='indicf5' and a.action=='estimate':
        p.error('Local IndicF5 uses no provider credits')
    if a.engine=='kokoro' and a.action=='estimate':
        p.error('Kokoro is local. No provider credits.')
    if a.engine=='piper' and a.action in ('list','estimate'):
        p.error('Piper requires installed files. No cloud discovery or pricing.')
    try:
        print(json.dumps(run(a),ensure_ascii=False))
    except (OSError,ValueError,KeyError,TypeError,subprocess.SubprocessError) as exc:
        print(str(exc) if isinstance(exc,ValueError) else 'Check inputs, provider response and installed tools',file=sys.stderr)
        return 1
    return 0


if __name__=='__main__':
    sys.exit(main())
