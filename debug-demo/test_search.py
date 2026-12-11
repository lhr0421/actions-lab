import unittest
from search import find_titles

class SearchTests(unittest.TestCase):
    def test_case_insensitive(self):
        self.assertEqual(
            find_titles(['일정 API 구현', '문서 정리'], ' api '),
            ['일정 API 구현'],
        )

    def test_korean_query(self):
        self.assertEqual(
            find_titles(['일정 API 구현', '문서 정리'], '문서'),
            ['문서 정리'],
        )

if __name__ == '__main__':
    unittest.main()
