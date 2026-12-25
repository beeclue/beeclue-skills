"""No network or live session data needed."""
import json,sys,unittest,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import budget as b

class Accounting(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)
        self.path=self.root/'events'
        self.p=b.rates()
        self.p['target']=.50  # explicit legacy target for boundary tests
        self.u=b.usage([dict(id='a',input=20000,cached_input=10000,output=1000)])
    def test_price(self):
        r=b.report(self.u,self.p,{'estimated_new_credits':0},'fixture')
        self.assertEqual(r['model_usd'],.124)
        self.assertEqual(r['uncached_input'],10000)
        self.assertEqual(r['status'],'within')
        self.assertEqual(r['output_only_headroom'],9400)
    def test_boundary(self):
        for n,status in [(12500,'within'),(12501,'over')]:
            r=b.report(b.usage([dict(id='x',input=0,cached_input=0,output=n)]),self.p,{'estimated_new_credits':0},'fixture')
            self.assertEqual(r['status'],status)
    def test_unknown(self):
        self.assertIsNone(b.report(None,self.p,{},'none')['estimated_usd'])
        r=b.report(self.u,self.p,{'estimated_new_credits':10},'fixture')
        self.assertEqual(r['status'],'unknown')
        self.assertIsNone(r['estimated_usd'])
    def test_voice(self):
        r=b.report(self.u,dict(self.p,voice_usd_per_credit=.04),dict(estimated_new_credits=10,estimated_reused_credits=99),'fixture')
        self.assertAlmostEqual(r['estimated_usd'],.524)
        self.assertEqual(r['status'],'over')
    def test_bad_rates(self):
        for x in [-1,float('nan'),True]:
            self.path.write_text(json.dumps(dict(self.p,output=x)))
            with self.assertRaises(ValueError): b.rates(self.path)
    def test_session(self):
        def event(t,x):return json.dumps(dict(type=t,payload=x,timestamp='ts'))
        def count(n):return event('event_msg',dict(type='token_count',info=dict(total_token_usage=dict(input_tokens=n,cached_input_tokens=n//2,output_tokens=n//10))))
        rows=[event('turn_context',dict(model=self.p['model'])),count(100),
              event('response_item',dict(role='user')),count(120),count(120),count(200)]
        self.path.write_text('\n'.join(rows))
        u,_=b.counters(self.path,self.p['model'])
        self.assertEqual((u['input'],u['cached_input'],u['output'],u['calls']),(100,50,10,2))
        with self.assertRaises(ValueError): b.counters(self.path,'other')
        self.path.write_text('\n'.join(rows+[count(1)]))
        with self.assertRaises(ValueError): b.counters(self.path,self.p['model'])
    def test_handoff(self):
        self.path.write_text(json.dumps(dict(hook='z'*600,voice='private',approval=True)))
        data=b.handoff(self.root,[self.path]*6)
        self.assertEqual(len(data['recent']),3)
        self.assertEqual(len(data['recent'][0]['hook']),130)
        self.assertEqual(set(data['recent'][0]),{'hook'})
        with self.assertRaises(ValueError): b.handoff(self.root,[Path(__file__)])
    def test_duplicates(self):
        self.path.write_text((json.dumps(dict(id='x',input=4,output=1,cached_input=1))+'\n')*2)
        with self.assertRaises(ValueError): b.supplied(self.path,self.p)
if __name__=='__main__': unittest.main()
