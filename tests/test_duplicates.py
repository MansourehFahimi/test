import unittest

from csv_quality import duplicate_count


class DuplicateTests(unittest.TestCase):
    def test_exact_duplicates_beyond_first(self):
        self.assertEqual(duplicate_count([["1", "A"], ["2", "B"], ["1", "A"], ["1", "A"]]), 2)

    def test_no_normalization_or_empty_dataset(self):
        self.assertEqual(duplicate_count([["1", "A"], ["1", "a"], ["1", " A"]]), 0)
        self.assertEqual(duplicate_count([]), 0)


if __name__ == "__main__":
    unittest.main()
