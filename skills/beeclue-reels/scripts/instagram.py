"""Optional Instagram professional account publishing. Separate from production."""
import argparse, hashlib, json, os, re, sys
from pathlib import Path
from urllib.parse import urlencode,urlsplit
from urllib.request import Request,build_opener
from voices import NoRedirect

def graph(version,path,data=None):
    req=Request('https://graph.facebook.com/'+version+'/'+path,
                data=urlencode(data).encode() if data else None,
                headers={'Authorization':'Bearer '+os.environ['IG_PAGE_ACCESS_TOKEN']})
    with build_opener(NoRedirect).open(req,timeout=30) as response:
        return json.load(response)

def run(a,send=graph):
    uid=os.environ.get('IG_USER_ID','')
    version=os.environ.get('IG_GRAPH_VERSION','')
    missing=[k for k in ['IG_USER_ID','IG_GRAPH_VERSION','IG_PAGE_ACCESS_TOKEN'] if not os.environ.get(k,'').strip()]
    if missing: raise ValueError('Missing '+', '.join(missing))
    if not re.fullmatch(r'v[0-9]+\.[0-9]+',version) or not uid.isdigit():
        raise ValueError('Check IG_USER_ID and IG_GRAPH_VERSION')
    if a.account!=uid: raise ValueError('Account mismatch')
    caption=a.caption.read_text().strip()
    link=os.environ.get('IG_VIDEO_URL','')
    u=urlsplit(link)
    if not caption or u.scheme!='https' or not u.hostname or u.username or u.fragment:
        raise ValueError('Require caption and approved hosted HTTPS IG_VIDEO_URL')
    fingerprint=hashlib.sha256(json.dumps([uid,link,caption]).encode()).hexdigest()
    def record(stage,**values):
        obj=dict(stage=stage,fingerprint=fingerprint,**values)
        with a.state.open('x' if stage=='creating' else 'w') as f: json.dump(obj,f)
        return obj
    if a.action=='plan':
        return dict(account=uid,caption_chars=len(caption),fingerprint=fingerprint,network=False)
    if a.state.is_symlink(): raise ValueError('Use a regular state path')
    if a.action=='create':
        if not a.approve_upload_once: raise ValueError('Upload approval required')
        record('creating')
        cid=send(version,uid+'/media',dict(media_type='REELS',video_url=link,caption=caption))['id']
        if not str(cid).isdigit(): raise ValueError('Check container manually')
        return record('created',container=str(cid))
    state=json.loads(a.state.read_text())
    if state['fingerprint']!=fingerprint or state['stage']!='created':
        raise ValueError('Changed inputs or prior attempt. Inspect state and account before proceeding.')
    cid=state['container']
    if not re.fullmatch('[0-9]+',cid): raise ValueError('Invalid container')
    status=send(version,cid+'?fields=status_code')['status_code']
    if a.action=='status' or status!='FINISHED': return dict(status=status,published=False)
    if not a.approve_publish_once: raise ValueError('Publication approval required')
    # Claim this approved container once, even if two invocations race.
    with a.state.with_name(a.state.name+'.publish-lock').open('x') as lock:
        lock.write(cid)
    record('publishing',container=cid)
    media=send(version,uid+'/media_publish',dict(creation_id=cid))['id']
    return record('published',container=cid,media=media)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['plan','create','status','publish'])
    p.add_argument('account')
    p.add_argument('caption',type=Path)
    p.add_argument('state',type=Path)
    p.add_argument('--approve-upload-once',action='store_true')
    p.add_argument('--approve-publish-once',action='store_true')
    a=p.parse_args()
    try: print(json.dumps(run(a)))
    except Exception as e:
        print(json.dumps(dict(ok=False,error=str(e) if type(e)==ValueError else 'Check configuration, state and account. Never retry blindly.')))
        sys.exit(1)
