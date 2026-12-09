import unittest
from counter import LineCounter

class CounterTest(unittest.TestCase):
    def test_crossing(self):
        c=LineCounter()
        c.update([(1,20)],50,0)
        c.update([(1,49)],50,1)
        self.assertEqual(c.update([(1,70)],50,2),(0,1))
        self.assertEqual(c.update([(1,20)],50,3),(1,1))
    def test_expired_track(self):
        c=LineCounter(max_age=2)
        c.update([(1,20)],50,0)
        self.assertEqual(c.update([(1,70)],50,4),(0,0))

if __name__=="__main__":
    unittest.main()
