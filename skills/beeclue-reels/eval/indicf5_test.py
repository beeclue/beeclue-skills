import sys,tempfile,unittest,wave,os
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import indicf5_local as adapter

class Test(unittest.TestCase):
    def test_offline(self):
        with patch.dict(os.environ,{},clear=True):
            self.assertTrue(adapter.status()['missing'])
            self.assertIsNone(adapter.status()['voice_default'])
    def test_permissions(self):
        with tempfile.TemporaryDirectory() as tmp:
            ref=Path(tmp)/'in.wav'
            with wave.open(str(ref),'wb') as f:
                f.setparams((1,2,24000,0,'NONE',''))
                f.writeframes(bytes(100))
            trans=ref.with_suffix('.txt')
            trans.write_text('नमस्ते')
            flags=['approve_local_once','license_reviewed','speaker_consent','model_code_reviewed']
            a=SimpleNamespace(voice='test',reference_wav=ref,reference_transcript=trans,**dict.fromkeys(flags,True))
            for k in flags:
                with patch.object(a,k,False): self.assertRaises(ValueError,adapter.inputs,a)
            self.assertEqual(adapter.inputs(a),'नमस्ते')
            trans.write_text(' ')
            self.assertRaises(ValueError,adapter.inputs,a)
if __name__=='__main__':unittest.main()
