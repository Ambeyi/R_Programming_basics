import unittest
from profiler import profile

class ProfilerTests(unittest.TestCase):
    def test_known_effect(self):
        g,e=profile([{'x':'a','y':1},{'x':'a','y':3},{'x':'b','y':5},{'x':'b','y':7}],'y',['x'])
        self.assertEqual([r['mean'] for r in g],[2,6])
        self.assertAlmostEqual(e[0]['eta_squared'],0.8)
    def test_constant(self):
        self.assertIsNone(profile([{'x':'a','y':2},{'x':'b','y':2}],'y',['x'])[1][0]['eta_squared'])
    def test_singleton(self):
        self.assertIsNone(profile([{'x':'a','y':2}],'y',['x'])[0][0]['sd'])
    def test_feature_specific_missingness(self):
        _,e=profile([{'x':'a','z':'','y':1},{'x':'','z':'b','y':3},{'x':'a','z':'b','y':''}],'y',['x','z'])
        self.assertEqual([r['usable_rows'] for r in e],[1,1])
        self.assertEqual([r['overall_mean'] for r in e],[1,3])
    def test_empty(self):
        g,e=profile([],'y',['x']);self.assertEqual(g,[]);self.assertIsNone(e[0]['eta_squared'])
    def test_nonfinite(self):
        for v in ['nan','inf','-inf','word']:
            with self.assertRaises(ValueError):profile([{'x':'','y':v}],'y',['x'])
    def test_exact_labels(self):
        g,_=profile([{'x':v,'y':1} for v in ['A','a',' a']],'y',['x'])
        self.assertEqual(len(g),3)
    def test_bad_configuration(self):
        for f in [[],['x','x'],['y']]:
            with self.assertRaises(ValueError):profile([],'y',f)
    def test_one_level(self):
        _,e=profile([{'x':'a','y':1},{'x':'a','y':2}],'y',['x'])
        self.assertEqual(e[0]['eta_squared'],0)

if __name__=='__main__':unittest.main()
