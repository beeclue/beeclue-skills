import contextlib,io,json,os,sys,unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import kokoro_local,voice_gate

class Casting(unittest.TestCase):
    def gate(self,*args,key=False,installed=True):
        stream=io.StringIO()
        bank={'en-us':['af_demo','am_demo']} if installed else {}
        with patch.dict(os.environ,{'ELEVENLABS_API_KEY':'fixture'} if key else {},clear=True),patch.object(kokoro_local,'catalog',return_value=bank),patch.object(sys,'argv',['gate',*args]),contextlib.redirect_stdout(stream):
            code=voice_gate.main()
        data=json.loads(stream.getvalue())
        self.assertEqual(code,0 if data['ready'] else 1)
        return data
    def test_missing(self):
        d=self.gate()
        self.assertEqual(d['suggested_path'],'kokoro')
        self.assertIsNone(d['voice_default'])
        self.assertTrue(d['missing'])
        self.assertFalse(d['ready'])
    def test_key(self):
        d=self.gate('--voice','narrator=af_demo',key=True)
        self.assertIsNone(d['suggested_path'])
        self.assertFalse(d['ready'])
        self.assertIn('elevenlabs',d['paths'])
        self.assertIn('kokoro',d['paths'])
    def test_roles(self):
        args=['--mode','kokoro','--role','a','--role','b','--voice','a=af_demo','--approve-local-once']
        self.assertEqual(self.gate(*args)['unassigned'],['b'])
        self.assertFalse(self.gate(*args,'--voice','b=unknown')['ready'])
        self.assertTrue(self.gate(*args,'--voice','b=am_demo')['ready'])
        self.assertFalse(self.gate(*args)['ready'])
    def test_approval(self):
        args=['--mode','kokoro','--voice','narrator=af_demo']
        self.assertFalse(self.gate(*args)['ready'])
        self.assertFalse(self.gate(*args,'--approve-local-once',installed=False)['ready'])
        self.assertTrue(self.gate(*args,'--approve-local-once',key=True)['ready'])
    def test_unavailable(self):
        self.assertIsNone(self.gate(installed=False)['suggested_path'])
        self.assertFalse(self.gate('--mode','elevenlabs','--voice','narrator=demo')['ready'])

if __name__=='__main__': unittest.main()
