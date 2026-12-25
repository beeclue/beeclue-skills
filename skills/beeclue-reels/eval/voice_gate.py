"""Exercise preflight without credentials, synthesis or network."""
import json, os, subprocess, sys
from pathlib import Path
gate = Path(__file__).resolve().parents[1]/'scripts'/'voice_gate.py'
def test(ok,*args,**env):
    proc=subprocess.run([sys.executable,gate,*args],env={'PATH':os.environ['PATH'],**env},capture_output=True,text=True)
    assert proc.returncode==(0 if ok else 1),proc.stderr
    assert 'SENSITIVE_TEST' not in proc.stdout+proc.stderr
    assert json.loads(proc.stdout)['ready']==ok
key={'ELEVEN_LABS_API_KEY':'SENSITIVE_TEST'}
test(False)
test(False,ELEVEN_LABS_API_KEY='  ')
test(False,**key)
test(True,'--mode','elevenlabs','--voice','narrator=test',**key)
test(False,**key)
test(True,'--mode','elevenlabs','--voice','narrator=test',ELEVENLABS_API_KEY='SENSITIVE_TEST')
test(False,'--role','a','--role','b','--voice','a=test',**key)
test(False,'--mode','local','--voice','narrator=test')
test(True,'--mode','local','--voice','narrator=test','--approve-local-once')
test(False,'--mode','local','--voice','narrator=test')
test(True,'--mode','recording')
test(True,'--mode','silent')
test(False,'--mode','silent','--require','EXTRA_API_KEY')
test(True,'--mode','silent','--require','EXTRA_API_KEY',EXTRA_API_KEY='SENSITIVE_TEST')
print('PASS 14 voice gate scenarios')
