"""Offline v1.3 regressions. All provider replies and insights are synthetic."""
import base64
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import wave

S=Path(__file__).resolve().parents[1]/'scripts'
sys.path.insert(0,str(S))
import voices
from editorial_test import fixture
import editor
import delivery


class Studio(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d=Path(tmp.name)
        self.text=self.d/'line.txt'
        self.text.write_text('Hello there')
        self.out=self.d/'line.wav'
        spec=dict(slug='test',scenes=[dict(line='Hello there',role='host')])
        (self.d/'reel.json').write_text(json.dumps(spec))
        (self.d/'editorial.json').write_text(json.dumps(fixture(spec)))
        self.args=['audition','--engine','elevenlabs','--spec',str(self.d/'reel.json'),'--text',str(self.text),'--out',str(self.out),
                   '--reel','test','--role','host','--voice','demo','--model','example',
                   '--rate','1','--remaining','50','--max-credits','20']

    def call(self,args):
        with patch.object(sys,'argv',['voices.py']+args):
            return voices.main()

    def test_discovery(self):
        with patch.object(voices,'request',side_effect=[
            dict(voices=[dict(name='A')],has_more=True,next_page_token='ab+'),
            dict(voices=[dict(name='B')],has_more=False)]) as req:
            self.assertEqual([v['name'] for v in voices.discover()],['A','B'])
            self.assertIn('ab%2B',req.call_args.args[0])

    def test_budget(self):
        self.assertEqual(voices.estimate('12345',.5,2,2)['estimated_cost'],.006)
        with patch.object(voices,'request',side_effect=AssertionError('unexpected billing')):
            self.assertEqual(self.call(self.args),1)
            self.assertEqual(self.call(self.args+['--approve-cloud-once','--remaining','1']),1)
            self.assertEqual(self.call(self.args+['--engine','piper']),1)
        self.assertFalse(self.out.exists())

    def test_preview(self):
        raw=self.d/'fake.wav'
        with wave.open(str(raw),'wb') as w:
            w.setparams((1,2,16000,0,'NONE',''))
            w.writeframes(bytes(192000))
        with patch.object(voices,'request',return_value=dict(audio_base64=base64.b64encode(raw.read_bytes()))):
            self.assertEqual(self.call(self.args+['--approve-cloud-once']),0)
        with wave.open(str(self.out)) as w:
            self.assertEqual(w.getnframes(),5*w.getframerate())

    def test_local_adapter(self):
        fake=self.d/'piper'
        fake.write_text("""#!/bin/sh
test "$1" = -m && test -f "$2" && test "$3" = -f || exit 1
cat >/dev/null
ffmpeg -v error -f lavfi -i anullsrc -t 1 "$4"
""")
        fake.chmod(0o700)
        model=self.d/'model.onnx'
        model.touch()
        Path(str(model)+'.json').write_text('{}')
        with patch.dict(os.environ,PATH=str(self.d)+os.pathsep+os.environ['PATH']):
            args=self.args+['--engine','piper','--voice',str(model),'--license-reviewed']
            self.assertEqual(self.call(args),1)
            self.assertEqual(self.call(args+['--approve-local-once']),0)
            self.assertTrue(self.out.is_file())

    def test_lips(self):
        words=[dict(start=0,end=.5)]
        result=editor.lips(words,{'a':[[0,0]]*30},[['a',0,1]],60,{'a':[[.6,1]]})
        self.assertEqual(len(result['review']),2)

    def test_late(self):
        flags=editor.lips([dict(start=.2,end=.8)],{'s':[[0]]*25+[[1]]*35},[['s',0,1]],60,{})
        self.assertEqual(flags['review'][0][2],'late mouth onset')

    def test_offscreen(self):
        result=editor.lips([dict(start=1,end=1.6)],{},[['s',1,2]],60,{},dict(s=[[1,2]]))
        self.assertEqual(result['offscreen_words'],1)
        self.assertFalse(result['review'])

    def test_subscription(self):
        with patch.object(voices,'request',return_value=dict(character_limit=100,character_count=37)):
            from argparse import Namespace
            quote=voices.run(Namespace(action='estimate',text=self.text,rate=1,
                                       remaining=None,per_thousand=None,account=True))
            self.assertEqual(quote['remaining'],63)
            self.assertIsNone(quote['estimated_cost'])

    def test_learning(self):
        row=dict(slug='one',hook='test',reach='20',saves='2',source='fixture',platform='a',
                 distribution='organic',topic='test',window_hours='48',duration_band='30-60')
        groups=editor.learn([row,dict(row,window_hours='168'),dict(row,reach='0')],'saves')
        self.assertEqual(len(groups),2)
        self.assertEqual(groups[0]['observations'][0]['per_reached'],.1)
        self.assertEqual(groups[0]['interpretation'],'baseline only')

    def test_story(self):
        story=dict(title='a',setting='lab',mechanism='trace',camera=['wide','tight'],
                   beats=[0,1],joke='pun',cast={},approved_cast={})
        hooks=[dict(line=str(i),clarity=i,visual=2,curiosity=3,reason='fixture') for i in range(3)]
        result=editor.compare(dict(story,hooks=hooks,cast={'new':{}}),[story])
        self.assertEqual(len(result['history'][0]['review']),5)
        self.assertEqual(result['ranking'][0]['hook'],'2')
        self.assertTrue(result['changes'])

    def test_delivery(self):
        def cmd(*args):
            subprocess.run(args,check=True,cwd=self.d,capture_output=True)
        cmd('ffmpeg','-v','error','-f','lavfi','-i','color=s=1080x1920:r=30:d=1',
            '-f','lavfi','-i','sine=duration=1','-c:v','libx264','-preset','ultrafast','v.mp4')
        cmd('ffmpeg','-v','error','-i','v.mp4','-frames:v','1','cover.jpg')
        report=dict(ok=True,errors=[],review=[],sha256=delivery.digest(self.d/'v.mp4'),size=[1080,1920])
        (self.d/'qc.json').write_text(json.dumps(report))
        (self.d/'credits.txt').write_text('Original synthetic example')
        history=self.d/'posts.json'
        history.write_text('[]')
        platforms={k:dict(account='demo',caption='Example #demo',title='Example',location='Test',ai_label=True)
                   for k in ('instagram','shorts','tiktok')}
        data=dict(record='credits.txt',video='v.mp4',credits='credits.txt',cover='cover.jpg',qc='qc.json',history='posts.json',
                  platforms=platforms,slug='sample',ai_required=True,required=['Example'],silent=True)
        manifest=self.d/'input.json'
        def package(folder):
            manifest.write_text(json.dumps(data))
            delivery.prepare(manifest,self.d/folder)
        package('ok')
        for k in platforms:
            self.assertEqual(delivery.digest(self.d/'ok'/k/'video.mp4'),report['sha256'])
        platforms['instagram']['ai_label']=False
        with self.assertRaisesRegex(ValueError,'AI label'):
            package('blocked')
        platforms['instagram']['ai_label']=True
        history.write_text(json.dumps([dict(platform='instagram',account='@Demo',slug='other',sha256=report['sha256'])]))
        with self.assertRaisesRegex(ValueError,'duplicate'):
            package('blocked')
        self.assertFalse((self.d/'blocked').exists())


if __name__=='__main__':
    unittest.main()
