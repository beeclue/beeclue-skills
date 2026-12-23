import argparse, json, math, re, shutil, subprocess, sys
from pathlib import Path
import providers, qc

def ff(*args):
    return subprocess.check_output(['ffmpeg','-v','error','-nostdin','-xerror','-n',*map(str,args)])

def inspect(file):
    data=qc.probe(file)
    a=next((s for s in data['streams'] if s['codec_type']=='audio'),{})
    if a.get('codec_name')!='mp3':
        raise ValueError('Supply a readable MP3')
    tags={k.lower():v for k,v in {**data['format'].get('tags',{}),**a.get('tags',{})}.items()}
    return dict(title=tags.get('title') or file.stem,language=tags.get('language'),
                lyrics=next((v for k,v in tags.items() if k.startswith(('lyrics','uslt'))),None),
                mood=tags.get('mood'),genre=tags.get('genre'),rate=int(a['sample_rate']),
                channels=a['channels'],bps=a.get('bit_rate'),seconds=float(data['format']['duration']))

def audio_hash(file):
    return ff('-i',file,'-map','0:a:0','-c','copy','-f','hash','-').decode().strip()

def render(o,c,info):
    w,h,f,d=[c[k] for k in ('width','height','fps','seconds')]
    if not all(isinstance(x,int) and x>0 for x in (w,h,f,d)) or w%2 or h%2 or d<2:
        raise ValueError('Use even dimensions, positive integer fps and at least two seconds')
    slug=re.sub(r'[^\w-]+','-',info['title'].lower()).strip('-')[:60] or 'song'
    root=(o.output/slug).resolve()
    for i in range(1,10000):
        project=root if i==1 else root.with_name(f'{slug}-{i}')
        try:
            project.mkdir(parents=True)
            break
        except FileExistsError:
            continue
    else:
        raise ValueError('Choose another output directory')
    print('Project',project,flush=True)
    for name in ('audio','artwork','animation','thumbnail','final','metadata'):
        (project/name).mkdir()
    audio=project/'audio/original.mp3'
    art=project/'artwork/generated-artwork.png'
    loop=project/'animation/animation-clip.mp4'
    thumb=project/'thumbnail/thumbnail.jpg'
    final=project/'final'/f'{project.name}-final.mp4'
    meta=project/'metadata/project.json'
    shutil.copyfile(o.mp3,audio)
    if qc.digest(audio)!=qc.digest(o.mp3):
        raise ValueError('Audio copy mismatch')
    req=dict(style=o.style,prompt=o.prompt,width=w,height=h,fps=f,seconds=d)
    if o.scene:
        req["layers"]=json.loads(o.scene.read_text())
    record=dict(audio=info,request=req,source=o.source,original_sha256=qc.digest(audio))
    def stage(status):
        print(status,flush=True)
        record['status']=status
        meta.write_text(json.dumps(record,indent=2,ensure_ascii=False))
    stage('Preparing artwork')
    src=providers.image(c,req,art.parent,o.art)
    ff('-i',src,'-frames:v','1',art)
    def cover(x,y):
        return f'scale={x}:{y}:force_original_aspect_ratio=increase:flags=lanczos,crop={x}:{y},setsar=1'
    ff('-i',art,'-vf',cover(1280,720)+',eq=contrast=1.04:saturation=1.06','-frames:v','1','-q:v','2',thumb)
    stage('Building motion loop')
    clip=providers.animation(c,req,art,loop.parent,o.clip,o.local)
    enc=['-an','-c:v','libx264','-preset','fast','-crf',c['crf'],'-pix_fmt','yuv420p','-bf','0']
    if clip:
        record['motion']='supplied' if o.clip else 'adapter'
        # Omit both turnaround frames on the reverse leg.
        if not o.seamless and d>16:
            raise ValueError('Use at most 16 seconds for reverse playback')
        graph=f'fps={f},trim=end_frame={d*f},setpts=PTS-STARTPTS,'+cover(w,h)+',format=yuv420p'
        if not o.seamless:
            graph+=',split[a][b];[b]trim=start_frame=1,reverse,trim=start_frame=1,setpts=PTS-STARTPTS[r];[a][r]concat=n=2:v=1:a=0'
        ff('-i',clip,'-filter_complex','[0:v]'+graph+'[v]','-map','[v]','-r',f,*enc,loop)
    else:
        if not o.scene:
            raise ValueError('Supply a song-specific --scene JSON or use an animated --clip')
        try:
            import scene
        except ImportError:
            raise ValueError('Install Pillow >= 9.1 for scene animation or supply a clip')
        record['motion']=[layer['kind'] for layer in req['layers']]
        scene.render(art,loop,req,enc,info['title']+(info.get('lyrics') or '')+(o.prompt or ''))
    if float(qc.probe(loop)['format']['duration'])<1:
        raise ValueError('Animation too short')
    stage('Muxing original MP3')
    temp=final.with_suffix('.partial.mp4')
    length=math.ceil(info['seconds']*f)/f
    ff('-stream_loop','-1','-t',length,'-i',loop,'-i',audio,'-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',temp)
    stage('Checking full decode, timing and audio payload')
    report=qc.inspect(argparse.Namespace(video=temp,size=[w,h],fps=f,duration=info['seconds'],rate=info['rate'],silent=False))
    record['qc']=report
    streams=qc.probe(temp)['streams']
    for stream in streams:
        kind=stream['codec_type']
        seconds=float(stream['duration'])
        report[kind+'_seconds']=seconds
        if abs(seconds-info['seconds'])>1/f+0.03:
            report['errors'].append(kind+' duration')
    report['audio_identical']=audio_hash(audio)==audio_hash(temp)
    if not report['audio_identical']:
        report['errors'].append('audio payload changed')
    pic=qc.probe(thumb)['streams'][0]
    ff('-i',thumb,'-f','null','-')
    if (pic['width'],pic['height'])!=(1280,720):
        report['errors'].append('thumbnail dimensions')
    report['ok']=not report['errors']
    if not report['ok']:
        stage('Failed validation')
        raise ValueError(report['errors'])
    temp.rename(final)
    stage('Review warnings' if report['review'] else 'Validated')
    print(json.dumps(report,indent=2),final,thumb,sep='\n')

def main():
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['doctor','inspect','render'])
    p.add_argument('mp3',type=Path,nargs='?')
    p.add_argument('--config',type=Path,default=Path(__file__).resolve().parents[1]/'config.json')
    p.add_argument('--output',type=Path,default=Path('output'))
    for key in ('art','clip','scene'):
        p.add_argument('--'+key,type=Path)
    for key in ('style','prompt','source','mood','language'):
        p.add_argument('--'+key)
    for key in ('local','seamless'):
        p.add_argument('--'+key,action='store_true')
    o=p.parse_args()
    c=json.loads(o.config.read_text())
    caps=providers.capabilities(c)
    if o.action=='doctor':
        print(json.dumps(caps,indent=2))
        return
    if not all(caps['tools'][key] for key in ('ffmpeg','ffprobe')):
        p.error('Install FFmpeg with ffprobe and libx264')
    if not o.mp3:
        p.error('Provide MP3 path')
    info=inspect(o.mp3)
    for key in ('mood','language'):
        info[key]=getattr(o,key) or info[key]
    if o.action=='inspect':
        print(json.dumps(info,indent=2,ensure_ascii=False))
        return
    if not o.style or (not o.art and not o.prompt):
        p.error('Choose --style and provide --art or an adapter --prompt')
    render(o,c,info)

if __name__=='__main__':
    try:
        main()
    except (OSError,ValueError,KeyError,subprocess.SubprocessError) as exc:
        sys.exit('Video production stopped: '+str(exc))
