"""One customer-local decision image. No audio, network or production export."""
import argparse, hashlib, json, os, re
from pathlib import Path
from qc import digest

FOOTER='Built with beeclue-reels (github.com/beeclue/beeclue-skills)'

def frame_times(spec,length,extra):
    count=9 if extra else 10
    custom=spec.get('preview_times')
    if custom is not None:
        times=list(map(float,custom))
        if len(times)!=count or times!=sorted(set(times)) or not all(0<=x<length for x in times):
            raise ValueError(f'Supply {count} distinct ordered story timestamps')
    else:
        spans=[]
        for scene in spec['scenes']:
            spans.append(float(scene['seconds']))
        slots=[1]*len(spans)
        if len(spans)>count:
            spans=[length]
            slots=[1]
        while sum(slots)<count:
            i=max(range(len(slots)),key=lambda i:spans[i]/slots[i])
            slots[i]+=1
        times=[]
        start=0
        for d,n in zip(spans,slots):
            times.extend(round(start+(i+.55)*d/n,5) for i in range(n))
            start+=d
    return times

def font(size):
    from PIL import ImageFont
    for f in [os.getenv('BOARD_FONT'),'DejaVuSans.ttf','/System/Library/Fonts/Supplemental/Arial.ttf','C:/Windows/Fonts/arial.ttf']:
        if f:
            try: return ImageFont.truetype(f,size)
            except OSError: pass
    raise ValueError('Set BOARD_FONT to a local readable TrueType font')

def sheet(files,output):
    if len(files)!=10: raise ValueError('Expected exactly ten frames')
    try:
        from PIL import Image, ImageDraw, ImageOps
    except ImportError:
        raise ValueError('Install Pillow for the ten-frame preview') from None
    im=Image.new('RGB',(1932,1512),'#101822')
    draw=ImageDraw.Draw(im)
    label=font(24)
    for i,path in enumerate(files):
        x,y=26+380*(i%5),22+710*(i//5)
        with Image.open(path) as src:
            tile=ImageOps.contain(src.convert('RGB'),(360,640))
            im.paste(tile,(x+(360-tile.width)//2,y+(640-tile.height)//2))
        draw.text((x,y+663),f'{i+1:02d}',font=label,anchor='lm',fill='#a7deff')
        draw.line((x+52,y+663,x+360,y+663),fill='#344351',width=2)
    draw.rectangle((0,1430,1932,1512),fill='#f3f6fa')
    draw.text((966,1471),FOOTER,font=font(34),anchor='mm',fill='#142539')
    im.save(output)

def fingerprint(b,root,engine):
    files={}
    if engine=='hyperframes' and not b.get('project'):
        files['template']=digest(Path(__file__).resolve().parents[1]/'templates/motion/compact.html')
    refs=[b.get(k) for k in ('picture','font','gsap','outro','project')]
    refs.extend(s.get('art') for s in b['scenes'])
    for ref in filter(None,refs):
        p=(root/ref).resolve()
        if not p.is_relative_to(root): raise ValueError('Preview source outside project')
        for f in (p.rglob('*') if p.is_dir() else [p]):
            rel=f.relative_to(root)
            if any(x in ('.hyperframes','.git','node_modules','__pycache__') for x in rel.parts): continue
            if f.is_file():
                if not f.resolve().is_relative_to(root): raise ValueError('External preview asset')
                files[str(rel)]=digest(f)
    return hashlib.sha256(json.dumps([str(root),engine,b,files],sort_keys=True).encode()).hexdigest()

def check(build):
    path=build.args.approved_preview
    if not path: raise ValueError('Show --preview first. After explicit user approval pass --approved-preview PATH/board.json')
    proof=json.loads(path.read_text())
    if (proof.get('count')!=10 or proof.get('source')!=fingerprint(build.b,build.root,build.data['engine'])
        or proof.get('image')!=digest(path.with_name('board.png'))):
        raise ValueError('Preview changed. Rebuild and ask for fresh approval')

def capture(build,hf=None):
    b,o=build.b,build.out
    times=frame_times(b,build.length,build.extra)
    snaps=o/'snaps'
    snaps.mkdir()
    def extract(src,t,i):
        dst=snaps/f'still-{i:02d}.png'
        build.run('still',['ffmpeg','-v','error','-nostdin','-ss',str(t),'-i',src,'-frames:v','1',dst])
        return dst
    if hf:
        build.run('preview',[hf,'snapshot','--at',','.join(map(str,times)),'--out',snaps],build.project)
        files=sorted(snaps.glob('*.png'),key=lambda f:[int(v) if v.isdigit() else v for v in re.split(r'(\d+)',f.name)])
        # HyperFrames can append a diagnostic end frame. Match requested timestamps only.
        stamps={float(m[1]):p for p in files if (m:=re.search(r'-at-([0-9.]+)s[.]png$',p.name))}
        if stamps:
            files=[]
            for t in times:
                nearest=min(stamps,key=lambda x:abs(x-t),default=None)
                if nearest is None or abs(nearest-t)>.04:
                    raise ValueError('Missing preview timestamp. Check snapshots and timing.')
                files.append(stamps.pop(nearest))
        if len(files)!=len(times): raise ValueError('Unexpected snapshot count. Inspect preview log.')
    else:
        files=[extract(build.root/b['picture'],t,i) for i,t in enumerate(times)]
    if build.extra:
        t=build.extra*.78
        files.append(extract(build.root/b['outro'],t,10))
        times.append(build.length+t)
    image=o/'board.png'
    sheet(files,image)
    proof=dict(count=10,times=times,engine=build.data['engine'],image=digest(image),
               source=fingerprint(b,build.root,build.data['engine']))
    (o/'board.json').write_text(json.dumps(proof,indent=2))
    return dict(ok=True,preview='board.png',frames=10,status='awaiting user approval')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('output',type=Path)
    parser.add_argument('frames',type=Path,nargs=10)
    args=parser.parse_args()
    if args.output.exists(): parser.error('Choose a new PNG path')
    sheet(args.frames,args.output)
