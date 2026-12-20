"""Non-vocal timing cues for local rendering checks only."""
import wave,math,struct,pathlib
(pathlib.Path(__file__).parent / "public").mkdir(exist_ok=True)
for name,hz in [('tick',496),('click',784),('bell',988)]:
    with wave.open(str(pathlib.Path(__file__).parent/'public'/(name+'.wav')),'wb') as f:
        f.setparams((1,2,48000,0,'NONE',''))
        f.writeframes(b''.join(struct.pack('<h',int(20000*math.sin(2*math.pi*hz*t)*math.exp(-9*t)*min(t*200,1))) for t in (i/48000 for i in range(48000))))
