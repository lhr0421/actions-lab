import unittest
from totals import summarize

class SummaryTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(summarize([]), {'total': 0, 'done': 0})

    def test_partial(self):
        items = [{'done': True}, {'done': False}]
        self.assertEqual(summarize(items), {'total': 2, 'done': 1})

    def test_all_done(self):
        self.assertEqual(summarize([{'done': True}]), {'total': 1, 'done': 1})

if __name__ == '__main__':
    unittest.main()
