# CSV Quality Sandbox

A small Python practice project for checking tabular datasets. The repository is a sandbox for Git branches, pull requests and regression tests, separate from production or academic research projects.

## Requirements

Python 3.10 or later; no third-party dependencies.

## First check

`read_csv(path)` loads a UTF-8 CSV with a header and rejects empty or duplicate column names and inconsistent row widths. `summarize(header, rows)` reports column names and the data-row count.

```bash
python -m unittest discover -s tests -v
```

This demonstration loads the full CSV into memory and is intended for small, non-sensitive datasets. It is not a research benchmark.
