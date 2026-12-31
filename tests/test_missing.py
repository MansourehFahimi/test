import unittest

from csv_quality import missing_counts


class MissingValuesTests(unittest.TestCase):
    def test_empty_and_whitespace_cells(self):
        header = ["id", "label"]
        rows = [["1", ""], [" ", "NA"], ["3", "cat"]]
        self.assertEqual(missing_counts(header, rows), {"id": 1, "label": 1})

    def test_empty_data(self):
        self.assertEqual(missing_counts(["id"], []), {"id": 0})


if __name__ == "__main__":
    unittest.main()
