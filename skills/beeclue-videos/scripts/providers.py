"""Local file handoffs and independent JSON stdin adapters."""
import json, os, shutil, subprocess
from pathlib import Path

def capabilities(config):
    hosts=[name for name,key in [('Codex','CODEX_THREAD_ID'),('Claude','CLAUDECODE'),('Gemini','GEMINI_CLI')] if os.getenv(key)]
    return dict(host_hints=hosts, tools={name:bool(shutil.which(name)) for name in
                ['ffmpeg','ffprobe','whisper']},
                adapters={k:bool(config[k] and shutil.which(config[k][0]))
                          for k in ['image_command','animation_command']})

def generate(kind, config, request, target):
    command=config[kind+'_command']
    if not command:
        raise ValueError('No '+kind+' adapter. Use a host tool and pass its local file.')
    if not isinstance(command,list) or not shutil.which(command[0]):
        raise ValueError('Check executable for '+kind)
    subprocess.run(command,input=json.dumps(dict(request,output=str(target))),
                   text=True,check=True,timeout=1800)
    if not target.is_file() or not target.stat().st_size:
        raise ValueError(kind+' adapter produced no file')
    return target

def image(config, request, folder, supplied):
    if supplied:
        return supplied.resolve(strict=True)
    return generate('image',config,request,folder/'provider.png')

def animation(config, request, art, folder, supplied, local):
    if supplied:
        return supplied.resolve(strict=True)
    if config['animation_command'] and not local:
        return generate('animation',config,dict(request,image=str(art)),folder/'provider.mp4')
    return None
