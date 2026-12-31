import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from csv_quality import main


class CommandLineTests(unittest.TestCase):
    def test_json_report(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "data.csv"
            path.write_text("id,amount\n1,5\n1,5\n2,bad\n3,\n", encoding="utf-8")
            stdout = io.StringIO()
            with contextlib.redirect_stdout(stdout):
                self.assertEqual(main([str(path), "--numeric", "amount"]), 0)
            report = json.loads(stdout.getvalue())
            self.assertEqual(report["row_count"], 4)
            self.assertEqual(report["missing_counts"]["amount"], 1)
            self.assertEqual(report["duplicate_rows"], 1)
            self.assertEqual(report["invalid_numeric_counts"], {"amount": 1})

    def test_invalid_csv_exit_status(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.csv"
            path.write_text("id,amount\n1\n", encoding="utf-8")
            stderr = io.StringIO()
            with contextlib.redirect_stderr(stderr):
                self.assertEqual(main([str(path)]), 1)
            self.assertIn("expected 2", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
