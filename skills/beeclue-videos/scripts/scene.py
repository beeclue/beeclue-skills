"""Periodic scene layers in normalized coordinates. No camera transform."""
import hashlib, math, random, subprocess
from math import sin,cos,tau,pi
from PIL import Image, ImageDraw, ImageOps, ImageFilter

def mist(box,rng):
    w,h=box
    layer=Image.new('L',(2*w,h))
    draw=ImageDraw.Draw(layer)
    for _ in range(230):
        x,y=rng.random()*w,rng.gauss(.5,.12)*h
        a,b=rng.uniform(.04,.18)*w,rng.uniform(.04,.19)*h
        color=rng.randrange(40,230)
        for shift in (-w,0,w,2*w):
            draw.ellipse((x+shift-a,y-b,x+shift+a,y+b),color)
    mid=layer.filter(ImageFilter.GaussianBlur(max(2,h*.06))).crop((w//2,0,w//2+w,h))
    for y in range(h):
        alpha=sin(pi*y/h)**2
        row=mid.crop((0,y,w,y+1)).point(lambda p:p*alpha)
        mid.paste(row,(0,y))
    return mid

def make_layer(spec,size,rng,seconds):
    W,H=size
    x,y,w,h=[round(a*b) for a,b in zip(spec['box'],[W,H,W,H])]
    kind=spec['kind']
    speed=spec.get('cycles',1)
    if min(w,h)<2 or not isinstance(speed,int) or speed==0:
        raise ValueError('Use positive box sizes and nonzero integer cycles')
    opacity=spec.get('opacity',1)
    count=spec.get('count',7 if kind=='birds' else 70)
    points=[(rng.random(),rng.random(),rng.random(),rng.random()) for i in range(count)]
    if kind=='mist':
        tile=mist((max(32,w//3),h),rng)
        mask=Image.new('L',(w+tile.width,h))
        for i in range(0,mask.width,tile.width):
            mask.paste(tile,(i,0))
        feather=Image.new("L",(w,h))
        for i in range(w):
            a=min(1,i/(w*.13),(w-i-1)/(w*.13))
            mask_col=int(255*max(0,a))
            # Edge feather stays fixed while the texture travels.
            ImageDraw.Draw(feather).line((i,0,i,h),mask_col)
    elif kind not in ('birds','glints','embers','petals','rain','snow'):
        raise ValueError('Unknown scene layer '+kind)
    def paint(frame,t):
        from PIL import ImageChops
        if kind=='mist':
            dx=round((-t*speed%1)*tile.width)
            alpha=ImageChops.multiply(mask.crop((dx,0,dx+w,h)),feather)
            frame.paste((255,232,204),(x,y,x+w,y+h),alpha.point(lambda p:p*opacity))
            return
        scale=3 if kind=='birds' else 1
        overlay=Image.new('RGBA',(w*scale,h*scale))
        pen=ImageDraw.Draw(overlay)
        for i,(a,b,c,d) in enumerate(points):
            u=(a+t*speed)%1
            phase=tau*(d+t*(2+i%3))
            fade=min(1,u*9,(1-u)*9)
            alpha=int(255*opacity*fade)
            if kind=='birds':
                u=(t*speed+.13-.042*i)%1
                X=w*u
                Y=h*(.56-.25*u+(.11 if i%2 else -.11)*(1+i//2)*.49+.05*sin(tau*u+d))
                r=W*spec.get('span',.024)*(.34+.24*c)*min(1,.22+4*u,5*(1-u))
                if r<1: continue
                beat=tau*(t*round(seconds*(2.1+.55*a))+b)
                flap=sin(beat)*(.68+.28*cos(phase))
                Y+=r*.09*flap
                color=(49,38,42,int(246*opacity*min(1,u*12,(1-u)*12)))
                for side in (-1,1):
                    tip=flap+.18*sin(beat-.8)
                    wing=[(0,0),(.28,-.19-.45*flap),(.62,-.18-.72*flap),(1,-tip),
                          (.59,.015-.67*flap),(.31,.025-.31*flap),(0,.16)]
                    pen.polygon([((X+side*r*p)*scale,(Y+r*q)*scale) for p,q in wing],color)
                pen.ellipse(((X-r*.15)*scale,(Y-r*.05)*scale,(X+r*.15)*scale,(Y+r*.19)*scale),color)
            elif kind=='glints':
                k=(.5+.5*sin(phase+tau*t*(4+i%6)))**4
                X,Y=w*a,h*b+2*sin(phase)
                r=W*.008*k*(.3+c)
                pen.ellipse((X-r,Y,X+r,Y+max(1,H*.003)),(255,255,217,int(255*k*opacity)))
            else:
                X=w*b+W*.018*sin(phase)
                Y=h*(1-u if kind=='embers' else u)
                r=W*(.0007+.0015*c)
                if kind=='rain':
                    pen.line((X,Y,X-4,Y+r*6),(208,227,252,alpha),max(1,int(r*.35)))
                elif kind=='petals':
                    rx=2*r*(.3+abs(cos(phase)))
                    pen.ellipse((X-rx,Y-r,X+rx,Y+r),(255,154,163,alpha))
                else:
                    color=(255,220,136) if kind=='embers' else (245,250,255)
                    pen.ellipse((X-r,Y-r,X+r,Y+r),color+(alpha,))
        if scale>1:
            overlay=overlay.resize((w,h),Image.Resampling.LANCZOS)
        frame.paste(overlay,(x,y),overlay)
    return paint

def render(art,loop,req,enc,seed):
    size=req['width'],req['height']
    base=ImageOps.fit(Image.open(art).convert('RGB'),size,Image.Resampling.LANCZOS)
    rng=random.Random(hashlib.sha256(seed.encode()).digest())
    layers=[make_layer(s,size,rng,req['seconds']) for s in req['layers']]
    if not layers:
        raise ValueError('Choose visible motion layers')
    cmd=['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s',f'{size[0]}x{size[1]}',
         '-r',str(req['fps']),'-i','-',*map(str,enc),str(loop)]
    n=req['seconds']*req['fps']
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for i in range(n):
            if i%(req['fps']*3)==0:
                print(f'Animating scene {100*i//n}%',flush=True)
            frame=base.copy()
            for paint in layers:
                paint(frame,i/n)
            proc.stdin.write(frame.tobytes())
        proc.stdin.close()
        if proc.wait():
            raise ValueError('Scene encoder failed')
