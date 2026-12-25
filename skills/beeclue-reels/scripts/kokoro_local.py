"""Installed Kokoro ONNX assets only. No downloads or automatic voice."""
import os, importlib.util, wave, zipfile, re
from pathlib import Path
from qc import digest

LANG={'a':'en-us','b':'en-gb','e':'es','f':'fr-fr','h':'hi','i':'it','j':'ja','p':'pt-br','z':'cmn'}

def files():
    folder=Path.home()/'.faceless-shorts'/'kokoro'
    return tuple(Path(os.environ.get(k) or folder/name).expanduser().resolve()
                 for k,name in [('KOKORO_MODEL','kokoro-v1.0.onnx'),('KOKORO_VOICES','voices-v1.0.bin')])

def catalog():
    model,bank=files()
    if not importlib.util.find_spec('kokoro_onnx') or not model.is_file() or not bank.is_file():
        return {}
    try:
        with zipfile.ZipFile(bank) as z:
            names=sorted(n[:-4] for n in z.namelist() if re.fullmatch(r'[a-z][fm]_[A-Za-z0-9_-]+\.npy',n))
    except (OSError,zipfile.BadZipFile):
        return {}
    groups={}
    for name in names:
        if name[0] in LANG: groups.setdefault(LANG[name[0]],[]).append(name)
    return groups

def language(voice):
    for lang,names in catalog().items():
        if voice in names: return lang
    raise ValueError('Choose an installed Kokoro voice ID. Check KOKORO_MODEL, KOKORO_VOICES and the Python environment.')

def identity():
    return [digest(p) for p in files()]

def speak(text,voice,path):
    lang=language(voice)
    import numpy as np
    from kokoro_onnx import Kokoro
    model,bank=files()
    engine=Kokoro(str(model),str(bank))
    samples,rate=engine.create(text,voice=voice,lang=lang)
    samples=np.asarray(samples)
    if samples.ndim!=1 or not samples.size or not np.isfinite(samples).all() or not np.any(samples):
        raise ValueError('Kokoro returned no usable speech')
    with wave.open(str(path),'wb') as f:
        f.setparams((1,2,int(rate),0,'NONE',''))
        f.writeframes((np.clip(samples,-1,1)*32767).astype('<i2').tobytes())
    return lang
