"""Offline fixtures. These scores exercise boundary behavior, not creative judgment."""
import json,sys,unittest,tempfile,subprocess
from pathlib import Path
from unittest.mock import patch
S=Path(__file__).resolve().parents[1]/'scripts'
sys.path.insert(0,str(S))
import editorial as e
import budget,voices

def fixture(spec):
    r=e.draft(spec)
    r.update(audience='Test audience',takeaway='The screen changes when the dial turns.',
             retell='Turn the dial to change the display.',question='Which setting?',action='Pick one.',
             scene_purpose=['Show the dial']*len(spec['scenes']))
    if spec.get('educational'): r['beats']=dict(zip(e.BEATS,range(1,7)))
    for k in r['checks']:r['checks'][k]=dict(pass_check=True,evidence='Synthetic fixture for '+k)
    for k,n in e.WEIGHTS.items():r['scores'][k]=dict(points=n,reason='Boundary fixture for '+k)
    return r

class Review(unittest.TestCase):
    def setUp(self):
        self.s=dict(slug='demo',educational=True,scenes=[dict(line='Turn the dial.',seconds=2,title='Dial') for _ in range(6)])
        self.r=fixture(self.s)
    def test_six_independent_blocks(self):
        for k in e.CHECKS:
            r=fixture(self.s)
            r['checks'][k]['pass_check']=False
            result=e.assess(self.s,r)
            self.assertEqual(result['score'],100)
            self.assertFalse(result['ready'])
    def test_scores(self):
        self.assertEqual(sum(e.WEIGHTS.values()),100)
        for points,ready in [(20,True),(19,False),(21,False),(True,False)]:
            self.r['scores']['hook']['points']=points
            self.r['scores']['story']['points']=5
            self.r['scores']['retention']['points']=5
            self.assertEqual(e.assess(self.s,self.r)['ready'],ready)
    def test_beat_order(self):
        self.r['beats']['connection']=1
        self.assertFalse(e.assess(self.s,self.r)['ready'])
    def test_edits(self):
        self.s['scenes'][3]['line']='A completely different lesson'
        self.assertFalse(e.assess(self.s,self.r)['ready'])
    def test_unreviewed(self):
        self.assertFalse(e.assess(self.s,e.draft(self.s))['ready'])
    def test_not_explainer(self):
        s=dict(self.s,educational=False)
        self.assertTrue(e.assess(s,fixture(s))['ready'])
    def test_missing_scene_and_second_lesson(self):
        self.r['scene_purpose'].pop()
        self.r['takeaway']='One lesson. Another lesson.'
        self.assertEqual(len(e.assess(self.s,self.r)['issues']),2)
    def test_tiers(self):
        for tier,limit in [('simple',1.),('animated',2.),('premium',3.),('showcase',None)]:
            p=budget.rates(tier=tier)
            self.assertEqual(p['target'],limit)
            u=budget.usage([dict(id='one',input=0,cached_input=0,output=90000)])
            result=budget.report(u,p,{'estimated_new_credits':0},'fixture')
            self.assertEqual(result['status'],'over' if limit else 'unbudgeted')
            self.assertEqual(result['estimated_usd'],3.6)
    def test_premature_production(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            spec=root/'reel.json'
            spec.write_text(json.dumps(dict(self.s,hook='dial',goal='vote',format='demo',fresh='change',speech='elevenlabs')))
            for stage,flags in [('full',[]),('preview',['--preview'])]:
                r=subprocess.run([sys.executable,'-B',S/'compact.py',spec,root/stage,*flags],capture_output=True,text=True)
                self.assertIn('Missing editorial',r.stdout)
                self.assertFalse(list((root/stage).glob('*.log')) and list((root/stage).glob('0*.log')))
    def test_wrong_take(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            spec=root/'reel.json'
            spec.write_text(json.dumps(self.s))
            (root/'editorial.json').write_text(json.dumps(self.r))
            line=root/'line.txt'
            line.write_text('Different text')
            with patch.object(voices,'request',side_effect=AssertionError('provider contacted')),patch.object(sys,'argv',['voices.py','take','--engine','elevenlabs','--spec',str(spec),'--reel','demo','--role','narrator','--voice','fake','--text',str(line),'--out',str(root/'take.wav')]):
                self.assertEqual(voices.main(),1)

if __name__=='__main__':unittest.main()
