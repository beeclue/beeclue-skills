"""Optional IndicF5 adapter for a reviewed local snapshot and authorized voice."""
import json, importlib.util, os, wave, re
from pathlib import Path

def model_dir():
    raw=os.environ.get('INDICF5_MODEL','').strip()
    if not raw or not Path(raw).expanduser().is_absolute():
        return None
    return Path(raw).expanduser().resolve()

def status():
    root=model_dir()
    missing=[x for x in ('numpy','soundfile','torch','transformers') if importlib.util.find_spec(x) is None]
    if not root or not (root/'config.json').is_file() or not any(p.is_file() for pat in ('*.safetensors','*.bin','*.pt') for p in root.rglob(pat)):
        missing.append('INDICF5_MODEL (complete local snapshot)')
    return dict(missing=missing,requires='Authorized reference WAV, matching transcript, reviewed model code and per-Reel approvals',voice_default=None)

def inputs(a):
    if not (a.approve_local_once and a.license_reviewed and a.speaker_consent and a.model_code_reviewed):
        raise ValueError('Confirm local run, license, speaker consent and model code review')
    if not re.fullmatch('[a-zA-Z0-9_-]+',a.voice or ''):
        raise ValueError('Use a non-identifying local speaker alias')
    if not a.reference_wav or not a.reference_transcript:
        raise ValueError('Provide authorized reference WAV and matching transcript file')
    transcript=a.reference_transcript.read_text(encoding='utf-8').strip()
    if not transcript: raise ValueError('Empty reference transcript')
    try:
        with wave.open(str(a.reference_wav),'rb') as f:
            if not f.readframes(1): raise ValueError('Empty reference recording')
    except (wave.Error,EOFError):
        raise ValueError('Provide a readable PCM WAV') from None
    return transcript

def speak(a,text,out):
    transcript=inputs(a)
    if a.spec and json.loads(a.spec.read_text()).get('speech')!='indicf5':
        raise ValueError('Review a brief with speech indicf5')
    missing=status()['missing']
    if missing: raise ValueError('Missing '+', '.join(missing))
    os.environ.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1')
    import numpy as np
    import soundfile as sf
    from transformers import AutoModel
    model=AutoModel.from_pretrained(str(model_dir()),local_files_only=True,trust_remote_code=True)
    samples=np.asarray(model(text,ref_audio_path=str(a.reference_wav.resolve()),ref_text=transcript)).squeeze()
    if samples.ndim!=1 or not samples.size or not np.isfinite(samples).all() or not np.any(samples):
        raise ValueError('Check IndicF5 output')
    if samples.dtype==np.int16: samples=samples.astype('float32')/32768
    sf.write(str(out),samples,24000)
