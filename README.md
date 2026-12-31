# CSV Quality Sandbox

A small Python practice project for checking tabular datasets. This repository is a sandbox for Git branches, pull requests and regression tests, separate from production or academic research projects.

## Requirements

Python 3.10 or later; no third-party dependencies.

## Quick start

From the repository root:

```bash
python csv_quality.py examples/demo.csv --numeric amount
python -m unittest discover -s tests -v
```

The first command prints a structured JSON report. With the included example, there are three data rows, one missing label, one exact duplicate beyond the first occurrence, and one invalid populated amount.

## Checks

| Check | Interpretation |
| --- | --- |
| Structure | Requires a UTF-8 CSV header with unique, nonempty names and matching row widths |
| Summary | Reports column names and data-row count |
| Missing cells | Empty or whitespace-only values; strings such as NA are not automatically missing |
| Duplicates | Exact repeated rows beyond their first occurrence; no case or whitespace normalization |
| Numeric validation | Nonfinite and nonnumeric populated cells in explicitly selected columns; blank cells are reported separately |

Use `--numeric COLUMN` multiple times to validate multiple columns. Structural errors or unknown column names print an error and return a nonzero exit status.

This demonstration loads the full CSV into memory and is intended for small, non-sensitive datasets. It is not a research benchmark and does not modify the input data.
