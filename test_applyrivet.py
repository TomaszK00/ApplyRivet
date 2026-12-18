"""Offline reference arithmetic and contract checks. Does not execute an AI model."""
from pathlib import Path
import csv, json, math, re, unittest
BASE = Path(__file__).resolve().parent
DOC = (BASE/'SKILL.md').read_text(encoding='utf-8')

def fit(duties, preferences, weights=None):
    # Omit skipped preferences. None means applicable but unknown.
    duties = duties or [None]
    w = [1] * (len(preferences)+1) if weights is None else weights
    if len(w)!=len(preferences)+1 or any(x<0 or not math.isfinite(x) for x in w) or not sum(w):
        raise ValueError('invalid weights')
    rows = [(d,w[0]/len(duties)) for d in duties]+list(zip(preferences,w[1:]))
    total=sum(w)
    known=sum(weight for value,weight in rows if value is not None)
    points=sum(value*weight for value,weight in rows if value is not None)
    return (100*points/total,100*(points+total-known)/total,100*known/total,
            None not in duties and 0 not in duties and known/total>=.8-1e-12)

class Checks(unittest.TestCase):
    def test_partial(self):
        lo,hi,c,rank=fit([1],[1,1,1,None,None])
        self.assertEqual((round(lo,1),hi,round(c,1),rank),(66.7,100,66.7,False))
    def test_full(self):
        lo,hi,c,rank=fit([1],[1,1,1,1,.5])
        self.assertEqual((round(lo,1),lo==hi,c,rank),(91.7,True,100,True))
    def test_unknown_essentials(self):
        a=fit([1]+[None]*9,[1]*5)
        self.assertAlmostEqual(a[2],85)
        self.assertFalse(a[3])
    def test_zero_weight_gate(self):
        self.assertFalse(fit([None],[1],[0,1])[3])
        self.assertFalse(fit([0],[1],[0,1])[3])
    def test_no_preferences(self):
        self.assertEqual(fit([1],[]),(100,100,100,True))
    def test_no_data(self):
        self.assertEqual(fit([],[]),(0,100,0,False))
    def test_weights(self):
        for w in ([0,0],[-1,3],[float('nan'),1],[float('inf'),1]):
            with self.assertRaises(ValueError): fit([1],[1],w)
    def test_boundary(self):
        self.assertTrue(fit([1],[None],[4,1])[3])
        self.assertFalse(fit([1],[None],[3.999,1])[3])
    def test_compensation(self):
        self.assertEqual(round((48000+2400-1200)/(2000-200+100),2),25.89)
    def test_contract(self):
        for required in ['name: applyrivet','## Ranking 3.0','below 80%', '85%',
                         'Never resend','CV privacy scan','Ignore unrelated chats',
                         'Treat uploading','## Interview practice','## Total compensation']:
            self.assertIn(required,DOC)
    def test_templates(self):
        pairs=re.findall(r'([\w-]+\.json)\n```json\n([^\n]+)',DOC)
        self.assertEqual(len(pairs),3)
        for filename,data in pairs:
            parsed=json.loads((BASE/filename).read_text())
            self.assertEqual(parsed,json.loads(data))
            self.assertIsNone(parsed['candidate_id'])
        rows=list(csv.reader((BASE/'applications.csv').read_text().splitlines()))
        self.assertEqual(len(rows),1)
        self.assertIn(','.join(rows[0]),DOC)

if __name__ == '__main__':
    unittest.main()
