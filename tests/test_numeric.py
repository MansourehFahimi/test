import unittest

from csv_quality import invalid_numeric_counts


class NumericValidationTests(unittest.TestCase):
    def test_bad_numbers_and_missing_values(self):
        header = ["name", "amount"]
        rows = [["A", "1.2"], ["B", "bad"], ["C", "NaN"], ["D", "Infinity"], ["E", ""], ["F", "-2e3"]]
        self.assertEqual(invalid_numeric_counts(header, rows, ["amount"]), {"amount": 3})

    def test_unknown_column(self):
        with self.assertRaisesRegex(ValueError, "Unknown numeric column"):
            invalid_numeric_counts(["amount"], [], ["price"])

    def test_duplicate_selection(self):
        self.assertEqual(invalid_numeric_counts(["amount"], [["bad"]], ["amount", "amount"]), {"amount": 1})


if __name__ == "__main__":
    unittest.main()
