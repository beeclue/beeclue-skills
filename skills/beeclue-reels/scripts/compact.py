"""Small, project-local Reel builds. No publishing from this command."""
import argparse, hashlib, html, json, math, os, re, shutil, subprocess, sys, textwrap
from pathlib import Path
from qc import digest, probe
import budget, editorial
from budget import usage
from voices import estimate
import captions

HERE = Path(__file__).resolve().parent
PYTHON = [sys.executable, '-B']
FF = ['ffmpeg','-nostdin','-hide_banner','-nostats','-n']

def check(condition, message):
    if not condition:
        raise ValueError(message)

def save(path, obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

def duration(path, kind):
    stream = next((s for s in probe(path)['streams'] if s['codec_type']==kind),None)
    check(stream and 'duration' in stream, 'Missing timed '+kind+' stream')
    return float(stream['duration'])

def asset(root, name):
    p=(root/name).resolve()
    check(p.is_relative_to(root) and p.is_file(), 'Missing or external project asset')
    return p

def validate(b,root):
    check(re.fullmatch('[a-z0-9][a-z0-9-]*',b['slug']),'Use a lowercase slug')
    check(b.get('fresh') and b.get('hook') and b.get('goal') and b.get('format'),'Supply fresh, hook, goal and format')
    check(b.get('fps',60) in (24,25,30,50,60),'Invalid fps')
    check(b.get('speech','recording') in ('recording','silent','elevenlabs','piper','kokoro'),'Unknown speech mode')
    check(b['scenes'],'Empty scenes')
    check(not (b.get('picture') and b.get('project')),'Use one picture source')
    if b.get('project'):
        asset(root,Path(b['project'])/'index.html')
    total=0
    for s in b['scenes']:
        if 'subtitle' in s:
            check(isinstance(s['subtitle'],str) and s['subtitle'].strip() and s.get('line'),'Subtitle needs text and a spoken line')
        d=s['seconds']
        check(.25<=d<=180 and abs(d*b.get('fps',60)-round(d*b.get('fps',60)))<1e-6,'Use whole frames')
        check(s.get('motion','pop') in ('pop','drop','slide','zoom','hold','spin'),'Unknown motion')
        check(s.get('transition','cut') in ('cut','fade','wipe'),'Unknown transition')
        check(s.get('camera','still') in ('still','push','pull','pan'),'Unknown camera')
        for color in ['ink','paper','accent']:
            check(re.fullmatch('#[0-9a-fA-F]{6}',s.get(color,b.get(color,'#FFFFFF'))),'Use six-digit hex colours')
        for key in ('art','audio'):
            if s.get(key): asset(root,s[key])
        for t,fx in s.get('fx',[]):
            check(0<=t<d,'Effect outside scene')
            if fx not in ('tick','thump','ping','swish'): asset(root,fx)
        if s.get('line'):
            check(s['line'].strip() and b.get('speech')!='silent','Unexpected or empty line')
            check(b.get('speech','recording')!='recording' or s.get('audio'),'Provide recorded line audio')
        total+=d
    check(0<total<=600 and 0<=b.get('cover',0)<total,'Check cover and runtime')
    for key in ('music','outro','picture','gsap','font'):
        if b.get(key): asset(root,b[key])
    return round(total,6)

def aligned(meta,start,length):
    align=meta.get('alignment') or {}
    chars=align.get('characters',[])
    left=align.get('character_start_times_seconds',[])
    right=align.get('character_end_times_seconds',[])
    if not chars or len(chars)!=len(left) or len(left)!=len(right): return []
    text=''.join(chars)
    if len(text)!=len(chars): return []
    words=[dict(text=m.group(),start=start+left[m.start()],end=start+min(length,right[m.end()-1])) for m in re.finditer(r'\S+',text)]
    return list(captions.group(words))

class Build:
    def __init__(self,args):
        self.args=args
        self.root=args.spec.resolve().parent
        self.b=json.loads(args.spec.read_text())
        self.length=validate(self.b,self.root)
        check(not (args.plan and args.preview),'Choose plan or preview')
        if args.platform_check: check(args.platform_check.is_file(),'Missing platform checker')
        self.out=args.out.resolve()
        self.out.mkdir(parents=True,exist_ok=False)
        self.fps=self.b.get('fps',60)
        self.logs=0
        self.warnings=[]
        self.hits=0
        self.voice_cost=dict(mode=self.b.get('speech','recording'),estimated_new_credits=0,new_takes=0,cache_hits=0)

    def run(self,label,cmd,cwd=None):
        self.logs+=1
        log=self.out/f'{self.logs:02}-{label}.log'
        with log.open('w') as f:
            proc=subprocess.run(list(map(str,cmd)),cwd=cwd or self.root,stdout=f,stderr=subprocess.STDOUT)
        if proc.returncode:
            if label=='gate':
                info=json.loads(log.read_text())
                raise ValueError('Voice gate: '+str(info['missing']+info['actions']))
            raise ValueError(label+' failed. Inspect '+log.name)
        return log

    def plan(self):
        b=self.b
        for dep in ('ffmpeg','ffprobe'):
            check(shutil.which(dep),'Missing '+dep)
        if b.get('picture'):
            check(abs(duration(asset(self.root,b['picture']),'video')-self.length)<.04,'Picture duration mismatch')
            engine='import'
        else:
            result=self.run('route',['node',HERE.parent/'templates/motion/choose.mjs',self.args.spec.resolve()])
            engine=json.loads(result.read_text())['engine']
            check(engine=='hyperframes','Use selected native workflow ('+engine+') then supply picture')
            check(b.get('project') or b.get('gsap'),'Supply a local gsap asset')
            check(b.get('project') or all(s.get('title') or s.get('art') for s in b['scenes']),'Blank scene')
        if b.get('outro'):
            self.extra=duration(asset(self.root,b['outro']),'video')
        else: self.extra=0
        self.total=round(self.length+self.extra,6)
        self.data=dict(engine=engine,seconds=self.total,scenes=len(b['scenes']),fresh=b['fresh'],
                       hook=b['hook'],goal=b['goal'],credits_required=b.get('speech')=='elevenlabs',source_bytes=self.args.spec.stat().st_size)
        save(self.out/'plan.json',self.data)
        if engine=='hyperframes':
            if not b.get('project'): self.compose()
            self.project=(self.root/b['project']).resolve() if b.get('project') else self.out/'visual'
            check(not self.out.is_relative_to(self.project),'Keep output outside the visual project')

    def compose(self):
        b=self.b
        project=self.out/'visual'
        project.mkdir()
        shutil.copyfile(asset(self.root,b['gsap']),project/'gsap.js')
        if b.get('font'): shutil.copyfile(asset(self.root,b['font']),project/'type.ttf')
        shots=[]
        start=0
        for i,s in enumerate(b['scenes']):
            art=''
            if s.get('art'):
                src=asset(self.root,s['art'])
                check(src.suffix.lower() in ('.svg','.jpg','.jpeg','.webp','.png'),'Unsupported artwork')
                name=str(i)+src.suffix.lower()
                shutil.copyfile(src,project/name)
                art=f'<img src="{name}" alt="">'
            def colour(k,default): return s.get(k,b.get(k,default))
            ink,paper,accent=colour('ink','#151720'),colour('paper','#FFF5DD'),colour('accent','#194CBB')
            title=html.escape(s.get('title',''))
            sub=html.escape(s.get('sub',''))
            shots.append(f'<section data-at="{start}" data-len="{s["seconds"]}" data-motion="{s.get("motion","pop")}" data-camera="{s.get("camera","still")}" data-transition="{s.get("transition","cut")}" style="color:{ink};background:{paper};--accent:{accent}"><main><h1>{title}</h1><div>{art}</div><p>{sub}</p></main></section>')
            start+=s['seconds']
        template=(HERE.parent/'templates/motion/compact.html').read_text()
        font="@font-face{font-family:Local;src:url(type.ttf)}" if b.get('font') else ''
        (project/'index.html').write_text(template.replace('FONT_RULE',font).replace('LENGTH',str(self.length)).replace('SHOTS',''.join(shots)))

    def narrate(self):
        b,a=self.b,self.args
        mode=b.get('speech','recording')
        jobs=[(i,s) for i,s in enumerate(b['scenes']) if s.get('line') and not s.get('audio')]
        if not jobs: return
        check(all('=' in v for v in a.voice),'Use --voice ROLE=ID')
        roles=sorted({s.get('role','narrator') for _,s in jobs})
        gate=PYTHON+[HERE/'voice_gate.py','--mode','local' if mode=='piper' else mode]
        for role in roles: gate+=['--role',role]
        for pair in a.voice: gate+=['--voice',pair]
        if a.approve_local_once: gate+=['--approve-local-once']
        self.run('gate',gate)
        cast=dict(pair.split('=',1) for pair in a.voice)
        if mode=='elevenlabs':
            check(a.approve_cloud_once and a.rate and a.remaining is not None and a.max_credits is not None,'Require cloud approval, rate, remaining and max credits')
        else:
            check(a.approve_local_once and a.license_reviewed,'Local approval and license review required')
        cache=self.root/'.reel-cache'/b['slug']
        check(cache.resolve().is_relative_to(self.root),'Cache outside project')
        cache.mkdir(parents=True,exist_ok=True)
        self.generated=set()
        local_hashes=[]
        if mode=='kokoro':
            from kokoro_local import identity as kokoro_identity
            local_hashes=kokoro_identity()
        pending=[]
        cost=0
        for i,s in jobs:
            role=s.get('role','narrator')
            voice=cast[role]
            identity=[mode,role,voice,a.model,s['line']]
            if mode=='kokoro':
                from kokoro_local import language
                identity=[mode,role,voice,language(voice),s['line'],*local_hashes]
            if mode=='piper':
                model=Path(voice).resolve()
                identity.extend([digest(model),digest(str(model)+'.json')])
            key=hashlib.sha256(json.dumps(identity).encode()).hexdigest()
            wav=cache/(key+'.wav')
            check(not wav.is_symlink() and not wav.with_suffix('.json').is_symlink(),'Unsafe cache')
            s['audio']=str(wav.relative_to(self.root))
            self.generated.add(i)
            if wav.is_file() and wav.with_suffix('.json').is_file():
                meta=json.loads(wav.with_suffix('.json').read_text())
                check(meta.get('reel')==b['slug'] and meta.get('role')==role and meta.get('engine')==mode and meta.get('sha256')==digest(wav),'Invalid cached narration')
                self.hits+=1
                continue
            check(not wav.exists() and not wav.with_suffix('.json').exists(),'Incomplete cache. Check provider usage before retry.')
            if wav in pending: continue
            pending.append(wav)
            if mode=='elevenlabs': cost+=estimate(s['line'],a.rate,None,a.remaining)['estimated_credits']
        if mode=='elevenlabs': check(cost<=min(a.remaining,a.max_credits),'Total exceeds narration budget')
        self.voice_cost.update(estimated_new_credits=cost,new_takes=len(pending),cache_hits=self.hits)
        if mode=='elevenlabs':
            self.voice_cost['credits_per_character']=a.rate
            self.voice_cost['estimated_reused_credits']=sum(estimate(s['line'],a.rate,None,a.remaining)['estimated_credits']
                for _,s in jobs if (self.root/s['audio']) not in pending)
        for i,s in jobs:
            wav=self.root/s['audio']
            if wav not in pending: continue
            pending.remove(wav)
            role=s.get('role','narrator')
            script=self.out/f'line-{i}.txt'
            script.write_text(s['line'])
            cmd=PYTHON+[HERE/'voices.py','take','--text',script,'--out',wav,'--role',role,'--reel',b['slug'],'--engine',mode,'--voice',cast[role]]
            cmd+=['--spec',a.spec.resolve(),'--review',(getattr(a,'review',None) or a.spec.with_name('editorial.json')).resolve()]
            if mode=='elevenlabs':
                cmd+=['--model',a.model,'--rate',a.rate,'--remaining',a.remaining,'--max-credits',a.max_credits,'--approve-cloud-once']
            else: cmd+=['--approve-local-once','--license-reviewed']
            self.run('speech',cmd)
            meta=json.loads(wav.with_suffix('.json').read_text())
            save(wav.with_suffix('.json'),dict(meta,sha256=digest(wav)))

    def sound(self):
        b=self.b
        args=FF[:]
        filters=[]
        tracks=[]
        cues=[]
        def layer(path,start,length,volume,group,source=None):
            i=len(tracks)
            if source: args.extend(['-f','lavfi','-i',source])
            else: args.extend(['-i',path])
            delay=round(start*1000)
            filters.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=duration={length},asetpts=PTS-STARTPTS,volume={volume},adelay={delay}:all=1,apad,atrim=duration={self.total}[a{i}]')
            tracks.append(group)
        start=0
        sounds={'ping':(988,.35),'tick':(1540,.06),'thump':(85,.23),'swish':(0,.26)}
        for i,s in enumerate(b['scenes']):
            d=s['seconds']
            if s.get('audio'):
                p=asset(self.root,s['audio'])
                length=duration(p,'audio')
                check(length<=d+.01,'Audio too long at '+str(round(start,2))+'s. Extend scene.')
                layer(p,start,d,1,'voice')
                if s.get('line'):
                    words=[]
                    if s.get('subtitle',s['line'])==s['line'] and i in getattr(self,'generated',set()):
                        words=aligned(json.loads(p.with_suffix('.json').read_text()),start,min(d,length))
                    if words: cues.extend(words)
                    else:
                        self.warnings.append(f'Scene {i+1}: check phrase timing')
                        cues.append((round(start*1000),round((start+min(d,max(.8,length)))*1000),textwrap.fill(s.get('subtitle',s['line']),26)))
            for at,name in s.get('fx',[]):
                if name in sounds:
                    freq,n=sounds[name]
                    src=f'sine=f={freq}:d={n}' if freq else f'anoisesrc=color=pink:seed=42:amplitude=0.16:d={n}'
                    layer(None,start+at,min(n,d-at),.75,'bed',src+f',afade=t=out:d={n}')
                else: layer(asset(self.root,name),start+at,d-at,.6,'bed')
            start+=d
        if b.get('music'): layer(asset(self.root,b['music']),0,self.length,.25,'bed')
        if b.get('outro') and any(x['codec_type']=='audio' for x in probe(self.root/b['outro'])['streams']):
            # Decode the closing cue before fan-in. Never let a late MP4 stream
            # race the other inputs or leak into the opening.
            cue=self.out/'outro.wav'
            self.run('outro',FF+['-i',self.root/b['outro'],'-map','0:a:0','-vn','-ar',48000,'-ac',2,'-c:a','pcm_f32le',cue])
            layer(cue,self.length,self.extra,1,'bed')
        if cues:
            self.warnings.extend(captions.audit(cues,self.total))
            (self.out/'captions.srt').write_text(''.join(f'{i}\n{captions.stamp(x)} --> {captions.stamp(y)}\n{t}\n\n' for i,(x,y,t) in enumerate(cues,1)))
        if not tracks: return False
        groups=[]
        for g in ('voice','bed'):
            labels=[f'[a{i}]' for i,k in enumerate(tracks) if k==g]
            if labels:
                filters.append(''.join(labels)+f'amix=inputs={len(labels)}:normalize=0[{g}]')
                groups.append(g)
        if len(groups)>1:
            filters+=['[voice]asplit=2[key][dry]','[bed][key]sidechaincompress=threshold=0.025:ratio=5:attack=12:release=250[duck]','[dry][duck]amix=inputs=2:normalize=0[mix]']
            groups=['mix']
        wav=self.out/'mix.wav'
        self.run('mix',args+['-filter_complex',';'.join(filters),'-map','['+groups[0]+']','-c:a','pcm_f32le',wav])
        norm='loudnorm=I=-14:TP=-1.6:LRA=11:print_format=json'
        log=self.run('measure',FF+['-i',wav,'-af',norm,'-f','null','-']).read_text()
        stats=json.loads(log[log.rfind('{'):log.rfind('}')+1])
        check(math.isfinite(float(stats['input_i'])),'Silent mix. Supply audible media or remove sound tracks.')
        for k,v in [('I','i'),('TP','tp'),('LRA','lra'),('thresh','thresh')]:
            norm+=f':measured_{k}='+stats['input_'+v]
        norm+=':offset='+stats['target_offset']+':linear=true'
        self.run('master',FF+['-i',wav,'-af',norm,'-ar',48000,self.out/'master.wav'])
        return True

    def build(self):
        if not self.args.plan:
            review=self.args.review or self.args.spec.with_name('editorial.json')
            self.verdict=editorial.verify(self.b,review)
            save(self.out/'editorial-check.json',self.verdict)
        self.plan()
        if self.args.plan: return self.data
        if self.args.preview:
            check(not self.b.get('picture'),'Use a contact sheet for imported footage')
        else:
            self.narrate()
            audio=self.sound()
        b,o=self.b,self.out
        if b.get('picture'): pic=self.root/b['picture']
        else:
            pic=o/'render.mp4'
            os.environ['HF_TELEMETRY_DISABLED']='1'
            os.environ['HYPERFRAMES_RENDER_LOCK_DIR']=str(o/'locks')
            (o/'locks').mkdir()
            hf=os.environ.get('HF_BIN','hyperframes')
            log=self.run('check',[hf,'check'],self.project)
            self.warnings.extend(l.strip()[:96] for l in log.read_text().splitlines() if '⚠' in l)
            if self.args.preview:
                times=[0,self.length*.5,max(0,self.length-.25)]
                self.run('preview',[hf,'snapshot','--at',','.join(map(str,times)),'--out',o/'snaps'],self.project)
                return dict(ok=True,preview='snaps',review=len(self.warnings))
            self.run('render',[hf,'render','--fps',self.fps,'--quality','high','--output',pic],self.project)
        cmd=FF+['-i',pic]
        fmt=f'fps={self.fps},scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1,setpts=PTS-STARTPTS'
        vf='[0:v]'+fmt+'[v]'
        idx=1
        if b.get('outro'):
            cmd+=['-i',self.root/b['outro']]
            vf='[0:v]'+fmt+'[x];[1:v]'+fmt+'[y];[x][y]concat=n=2:v=1:a=0[v]'
            idx+=1
        maps=['-map','[v]']
        if audio:
            cmd+=['-i',o/'master.wav']
            maps+=['-map',str(idx)+':a','-c:a','aac','-b:a','224k']
            idx+=1
        if (o/'captions.srt').exists():
            cmd+=['-i',o/'captions.srt']
            maps+=['-map',str(idx)+':s','-c:s','mov_text','-disposition:s:0','0']
        video=o/(b['slug']+'.mp4')
        self.run('encode',cmd+['-filter_complex',vf]+maps+['-c:v','libx264','-pix_fmt','yuv420p','-crf',16,'-preset','veryfast','-movflags','faststart',video])
        self.run('cover',FF+['-ss',b.get('cover',0),'-i',video,'-frames:v',1,'-q:v',2,o/'cover.jpg'])
        check((o/'cover.jpg').is_file(),'Cover missing')
        self.run('sheet',PYTHON+[HERE/'contact_sheet.py',video,o/'sheet.jpg'])
        self.run('preview',FF+['-i',o/'sheet.jpg','-vf','scale=540:-1','-frames:v',1,o/'preview.jpg'])
        qc=PYTHON+[HERE/'qc.py',video,'--duration',self.total,'--fps',self.fps]
        if not audio: qc+=['--silent']
        result=subprocess.run(list(map(str,qc)),capture_output=True,text=True)
        if result.stderr: (o/'qc.log').write_text(result.stderr)
        check(result.stdout.strip(),'QC failed. Inspect qc.log')
        (o/'qc.json').write_text(result.stdout)
        report=json.loads(result.stdout)
        self.warnings+=report['review']
        if self.args.platform_check:
            platform=self.run('platform',PYTHON+[self.args.platform_check.resolve(),video,'--platform','reels','--json-brief'])
            result=json.loads(platform.read_text())
            check(result['ok'] is True and not result.get('failed'),'Platform check failed')
            if result.get('warnings'): self.warnings.append('Review '+platform.name)
        timeline=[dict(kind='story',start=0,end=self.length)]
        if self.extra: timeline.append(dict(kind='outro',start=self.length,end=self.total))
        save(o/'timeline.json',timeline)
        save(o/'review.json',self.warnings)
        save(o/'context.json',dict(self.data,sha256=report['sha256'],review=len(self.warnings),qc=report['ok'],assets=[s.get('art') for s in b['scenes'] if s.get('art')],motions=[s.get('motion','pop') for s in b['scenes']] if not (b.get('picture') or b.get('project')) else []))
        return dict(ok=report['ok'],video=video.name,seconds=self.total,errors=report['errors'][:3],review=len(self.warnings),cache_hits=self.hits,usage=self.tokens,manual_review='preview.jpg, cover.jpg, playback, rights and release checks')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('spec',type=Path)
    p.add_argument('out',type=Path)
    for k in ('plan','preview','approve-cloud-once','approve-local-once','license-reviewed'):
        p.add_argument('--'+k,action='store_true')
    p.add_argument('--voice',action='append',default=[])
    p.add_argument('--model',default='eleven_multilingual_v2')
    p.add_argument('--rate',type=float)
    for k in ('remaining','max-credits'): p.add_argument('--'+k,type=int)
    budget.arguments(p)
    p.add_argument('--review',type=Path)
    p.add_argument('--brief',action='store_true')
    p.add_argument('--platform-check',type=Path)
    args=p.parse_args()
    try:
        tier=json.loads(args.spec.read_text()).get('tier','animated')
        price=budget.rates(args.rates,tier)
        tokens,scope,end=budget.measure(args,price)
        build=Build(args)
        build.tokens=tokens
        result=build.build()
        if not args.plan: result['editorial_score']=build.verdict['score']
        if result.get('video'):
            if args.meter:
                tokens,scope,end=budget.measure(args,price)
                result['usage']=tokens
            cost=budget.report(tokens,price,build.voice_cost,scope,end)
            cost.update(video=result['video'],sha256=json.loads((build.out/'qc.json').read_text())['sha256'])
            budget.store(build.out/'cost.json',cost)
            result.update(usd=cost['estimated_usd'],budget=cost['status'])
            budget.store(build.out/'next.json',budget.handoff(build.out,[build.out/'context.json'])['recent'][0])
        save(build.out/'summary.json',result)
    except Exception as e:
        if 'build' in locals():
            import traceback
            (build.out/'failure.log').write_text(''.join(traceback.format_tb(e.__traceback__)))
        result=dict(ok=False,error=str(e)[:175] if isinstance(e,ValueError) else type(e).__name__)
    brief={k:v for k,v in result.items() if k not in ('usage','manual_review')}
    print(json.dumps(brief if args.brief else result,ensure_ascii=False,separators=(',',':')))
    return int(not result.get('ok',True))
if __name__=='__main__': sys.exit(main())
