import tempfile
import unittest
from pathlib import Path

from csv_quality import read_csv, summarize


class CsvQualityTests(unittest.TestCase):
    def load(self, content):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.csv"
            path.write_text(content, encoding="utf-8")
            return read_csv(path)

    def test_quoted_commas_and_summary(self):
        header, rows = self.load("id,name\n1,\"Last, First\"\n2,Other\n")
        self.assertEqual(rows[0], ["1", "Last, First"])
        self.assertEqual(summarize(header, rows), {"columns": ["id", "name"], "row_count": 2})

    def test_empty_data(self):
        header, rows = self.load("id,name\n")
        self.assertEqual(summarize(header, rows)["row_count"], 0)

    def test_invalid_structure(self):
        for content in ("", "id,\n1,2\n", "id,id\n1,2\n", "id,name\n1\n"):
            with self.subTest(content=content):
                with self.assertRaises(ValueError):
                    self.load(content)


if __name__ == "__main__":
    unittest.main()
