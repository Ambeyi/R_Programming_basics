import unittest
from value import compare

def row(s,a,c,b):return dict(scenario=s,alternative=a,cost=c,benefit=b)
R=[row('1','A',1,2),row('1','B',2,4),row('2','A',1,3),row('2','B',2,2)]

class ValueTests(unittest.TestCase):
    def test_known_values(self):
        _,s=compare(R,[1]);self.assertEqual([r['mean_net_value'] for r in s],[1.5,1])
        self.assertEqual([r['mean_regret'] for r in s],[0.5,1])
    def test_ties_split(self):
        d,s=compare([row('1','A',1,1),row('1','B',1,1)],[0])
        self.assertEqual([r['win_share'] for r in s],[0.5,0.5])
        self.assertTrue(all(r['best_expected_value'] for r in s))
    def test_zero_weight(self):
        d,_=compare(R,[0]);self.assertEqual(d[0]['net_value'],-1)
    def test_missing_pair(self):
        with self.assertRaises(ValueError):compare(R[:-1],[1])
    def test_duplicate(self):
        with self.assertRaises(ValueError):compare(R+[R[0]],[1])
    def test_invalid_weights(self):
        for w in [[],[1,1],[-1],[float('nan')],[float('inf')]]:
            with self.assertRaises(ValueError):compare(R,w)
    def test_invalid_values(self):
        for bad in ['nan','inf','bad']:
            with self.assertRaises(ValueError):compare([row('1','A',bad,1),R[1]],[1])
    def test_empty_and_single(self):
        for rows in [[],R[:1]]:
            with self.assertRaises(ValueError):compare(rows,[1])
    def test_regret_identity(self):
        _,s=compare(R,[0,1,2])
        for w in [0,1,2]:
            entries=[r for r in s if r['weight']==w]
            totals=[r['mean_regret']+r['mean_net_value'] for r in entries]
            self.assertAlmostEqual(totals[0],totals[1])

if __name__=='__main__':unittest.main()
