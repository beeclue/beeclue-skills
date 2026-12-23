"""Synthesize an original bell melody and drone for offline tests."""
import math, subprocess, array
samples=array.array('h')
for n in range(44100*19+13230):
    t=n/44100
    y=.07*math.sin(math.tau*110*t)+.04*math.sin(math.tau*165*t)
    for i,f in enumerate([440,554.37,659.25,880,739.99,659.25,554.37,440,330]):
        u=t-i*2
        if u>=0:
            y+=min(1,u*80)*sum(a*math.exp(-u*d)*math.sin(math.tau*f*k*u)
                for a,d,k in [(.27,.8,1),(.09,1.3,2.01),(.04,2,3.53)])
    samples.append(int(32767*y*min(1,t*10,(19.3-t)/2)))
subprocess.run(['ffmpeg','-n','-v','error','-f','s16le','-ar','44100','-ac','1','-i','-','-metadata','title=Dawn Bells','-b:a','192k','dawn.mp3'],input=samples.tobytes(),check=True)
