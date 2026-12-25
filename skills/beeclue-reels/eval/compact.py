"""Offline regression. Generated assets stay in a disposable customer project."""
import json,os,subprocess,sys,tempfile,unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
scripts=Path(__file__).resolve().parents[1]/'scripts'
sys.path.insert(0,str(scripts))
import compact, instagram
from editorial_test import fixture

class Test(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name).resolve()
        self.b=dict(slug='counter',format='demo',goal='reply',hook='Check the dial',fresh='Instrument closeup',picture='proof.mp4',fps=30,scenes=[dict(seconds=2)])
    def call(self,name,*opts,ok=True):
        compact.save(self.root/'b.json',self.b)
        compact.save(self.root/'editorial.json',fixture(self.b))
        if not any(x in opts for x in ('--preview','--plan','--approved-preview')) and name!='unapproved':
            preview='preview-'+name
            if not (self.root/preview).exists(): self.call(preview,'--preview')
            opts=(*opts,'--approved-preview',self.root/preview/'board.json')
        r=subprocess.run([sys.executable,'-B',scripts/'compact.py',self.root/'b.json',self.root/name,*opts],capture_output=True,text=True)
        self.assertEqual(r.returncode==0,ok,r.stdout+r.stderr)
        return json.loads(r.stdout)
    def media(self):
        def ff(*args):
            subprocess.run(['ffmpeg','-v','error','-nostdin','-n',*args],cwd=self.root,check=True)
        ff('-f','lavfi','-i','testsrc2=s=270x480:r=30:d=2','-c:v','libx264','proof.mp4')
        ff('-f','lavfi','-i','sine=f=333:d=1.5','a.wav')
    def test_board(self):
        self.media()
        self.assertIn('approval',self.call('unapproved',ok=False)['error'])
        self.assertEqual(self.call('proof','--preview')['frames'],10)
        directory=self.root/'proof'
        proof=directory/'board.json'
        data=json.loads(proof.read_text())
        self.assertEqual(len(set(data['times'])),10)
        self.assertFalse((directory/'counter.mp4').exists())
        self.b['hook']='changed'
        self.assertIn('Preview changed',self.call('stale','--approved-preview',proof,ok=False)['error'])
        self.b['hook']='Check the dial'
        (directory/'board.png').write_bytes(b'changed')
        self.assertIn('Preview changed',self.call('tamper','--approved-preview',proof,ok=False)['error'])
    def test_import(self):
        self.media()
        self.b.update(music='a.wav',outro='proof.mp4',scenes=[dict(seconds=2,line='Kitna scroll karna padega?',subtitle='Kitna scroll?',audio='a.wav',fx=[[.1,'swish'],[.7,'ping']])])
        (self.root/'calls').write_text('{"id":"a","input":50,"cached_input":10,"output":20}')
        r=self.call('out','--usage',self.root/'calls')
        self.assertEqual(r['usage']['total'],70)
        cost=json.loads((self.root/'out'/'cost.json').read_text())
        self.assertEqual(cost['status'],'within')
        self.assertAlmostEqual(cost['estimated_usd'],.001124)
        self.assertTrue((self.root/'out'/'next.json').exists())
        self.assertEqual(r['seconds'],4)
        for f in ['captions.srt','sheet.jpg','preview.jpg','cover.jpg','timeline.json','qc.json','counter.mp4']:
            self.assertTrue((self.root/'out'/f).is_file())
        captions=(self.root/'out'/'captions.srt').read_text()
        self.assertIn('Kitna scroll?',captions)
        self.assertNotIn('karna padega',captions)
        self.call('out',ok=False)
    def test_outro_cue(self):
        self.media()
        subprocess.run(['ffmpeg','-v','error','-n','-i','proof.mp4','-i','a.wav','-c:v','copy','-c:a','aac','ending.mp4'],cwd=self.root,check=True)
        self.b.update(outro='ending.mp4',speech='silent')
        result=self.call('cue','--brief')
        self.assertEqual(result['budget'],'unknown')
        self.assertIsNone(result['usd'])
        import wave
        with wave.open(str(self.root/'cue/master.wav')) as wav:
            self.assertFalse(any(wav.readframes(48000)))
            wav.setpos(48000*2+5000)
            self.assertTrue(any(wav.readframes(10000)))
    def test_no_cloud(self):
        self.media()
        self.b.update(speech='elevenlabs')
        self.b['scenes'][0]['line']='Hello'
        with patch.dict(os.environ,{},clear=False):
            os.environ.pop('ELEVEN_LABS_API_KEY',None)
            os.environ.pop('ELEVENLABS_API_KEY',None)
            self.assertIn('ELEVEN',self.call('missing',ok=False)['error'])
            os.environ['ELEVEN_LABS_API_KEY']='dummy'
            self.assertIn('approval',self.call('blocked','--voice','narrator=fake',ok=False)['error'])
            self.assertIn('budget',self.call('cost','--voice','narrator=fake','--approve-cloud-once','--remaining','1','--rate','1','--max-credits','1',ok=False)['error'])
            self.b.update(speech='piper')
            self.assertIn('override',self.call('local','--voice','narrator=fake',ok=False)['error'])
    def test_data(self):
        row=dict(id='one',input=50,output=12,cached_input=4)
        self.assertEqual(compact.usage([row])['total'],62)
        self.assertIsNone(compact.usage([]))
        with self.assertRaises(ValueError): compact.usage([row,row])
        with self.assertRaises(ValueError): compact.usage([dict(row,cached_input=51)])
        for bad in [dict(motion='unknown'),dict(seconds=-1),dict(art='../outside'),dict(fx=[[3,'ping']])]:
            with self.assertRaises(ValueError):
                compact.validate(dict(self.b,picture=None,scenes=[dict(self.b['scenes'][0],**bad)]),self.root)
    def test_narration_cache(self):
        self.media()
        self.b.update(speech='elevenlabs',scenes=[dict(seconds=2,line='Hi')])
        spec=self.root/'brief.json'
        compact.save(spec,self.b)
        args=SimpleNamespace(spec=spec,out=self.root/'a',voice=['narrator=test'],rate=1,remaining=4,max_credits=4,model='test',approve_cloud_once=True,approve_local_once=False,plan=False,preview=False,platform_check=None)
        real=compact.Build.run
        calls=[]
        alignment=dict(characters=['H','i'],character_start_times_seconds=[0,.4],character_end_times_seconds=[.4,1])
        def run(build,label,cmd,cwd=None):
            if label!='speech': return real(build,label,cmd,cwd)
            calls.append(label)
            wav=Path(cmd[cmd.index('--out')+1])
            wav.write_bytes((self.root/'a.wav').read_bytes())
            compact.save(wav.with_suffix('.json'),dict(reel='counter',role='narrator',engine='elevenlabs',alignment=alignment))
        with patch.dict(os.environ,{'ELEVEN_LABS_API_KEY':'dummy'}),patch.object(compact.Build,'run',run):
            one=compact.Build(args)
            one.plan()
            one.narrate()
            one.sound()
            self.assertIn('00:00:01,000',(args.out/'captions.srt').read_text())
            args.out=self.root/'b'
            two=compact.Build(args)
            two.narrate()
            self.assertEqual((two.hits,len(calls)),(1,1))
            args.out=self.root/'c'
            args.approve_cloud_once=False
            with self.assertRaises(ValueError): compact.Build(args).narrate()
            args.approve_cloud_once=True
            args.out=self.root/'d'
            (self.root/two.b['scenes'][0]['audio']).write_bytes(b'changed')
            with self.assertRaises(ValueError): compact.Build(args).narrate()
    def test_instagram_mock(self):
        a=SimpleNamespace(account='123',action='plan',caption=self.root/'caption',state=self.root/'state',approve_upload_once=False,approve_publish_once=False)
        a.caption.write_text('Pick one')
        calls=[]
        def fake(v,path,data=None):
            calls.append(path)
            return {'id':'456','status_code':'FINISHED'}
        with patch.dict(os.environ,dict(IG_USER_ID='123',IG_GRAPH_VERSION='v1.0',IG_PAGE_ACCESS_TOKEN='dummy',IG_VIDEO_URL='https://media.example/v.mp4')):
            instagram.run(a,fake)
            self.assertFalse(calls)
            a.action='create'
            with self.assertRaises(ValueError): instagram.run(a,fake)
            a.approve_upload_once=True
            instagram.run(a,fake)
            with self.assertRaises(FileExistsError): instagram.run(a,fake)
            a.action='publish'
            with self.assertRaises(ValueError): instagram.run(a,fake)
            a.approve_publish_once=True
            self.assertEqual(instagram.run(a,fake)['stage'],'published')
            with self.assertRaises(ValueError): instagram.run(a,fake)
            self.assertEqual(calls.count('123/media_publish'),1)
if __name__=='__main__': unittest.main()
