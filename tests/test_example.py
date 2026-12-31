import json
import subprocess
import sys
import unittest
from pathlib import Path


class ExampleTests(unittest.TestCase):
    def test_documented_example(self):
        root = Path(__file__).resolve().parents[1]
        run = subprocess.run(
            [sys.executable, str(root / "csv_quality.py"), str(root / "examples" / "demo.csv"), "--numeric", "amount"],
            capture_output=True, text=True, check=True,
        )
        result = json.loads(run.stdout)
        self.assertEqual(result["row_count"], 3)
        self.assertEqual(result["missing_counts"]["label"], 1)
        self.assertEqual(result["duplicate_rows"], 1)
        self.assertEqual(result["invalid_numeric_counts"]["amount"], 1)


if __name__ == "__main__":
    unittest.main()
