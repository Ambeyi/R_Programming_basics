import unittest
from audit import audit


def records(*pairs):
    return [dict(participant_id=p, wave=w) for p, w in pairs]


class AuditTests(unittest.TestCase):
    def test_retention(self):
        c, t, p = audit(records(('a','1'),('b','1'),('a','2')), ['1','2'])
        self.assertEqual(t[0]['retention'], .5)
        self.assertEqual(t[0]['absent_next'], 1)
        self.assertEqual(c[1]['baseline_fraction'], .5)

    def test_return(self):
        c, t, p = audit(records(('a','1'),('a','3')), ['1','2','3'])
        self.assertEqual(c[2]['returning'], 1)
        self.assertEqual(c[2]['first_seen'], 0)
        self.assertEqual(p, [dict(pattern='101', participants=1)])

    def test_empty_baseline(self):
        c, t, p = audit(records(('a','2')), ['1','2'])
        self.assertIsNone(c[1]['baseline_fraction'])
        self.assertIsNone(t[0]['retention'])

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            audit(records(('a','1'),('a','1')), ['1','2'])

    def test_invalid_row(self):
        for pair in [('', '1'), ('a','3')]:
            with self.assertRaises(ValueError):
                audit(records(pair), ['1','2'])

    def test_invalid_waves(self):
        for waves in [['1'], ['1','1'], ['1','']]:
            with self.assertRaises(ValueError):
                audit(records(('a','1')), waves)

    def test_empty(self):
        with self.assertRaises(ValueError):
            audit([], ['1','2'])

    def test_order_independent_rows(self):
        rows=records(('a','1'),('b','2'),('a','2'))
        self.assertEqual(audit(rows,['1','2']), audit(rows[::-1],['1','2']))


if __name__ == '__main__':
    unittest.main()
