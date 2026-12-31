"""Small, dependency-free CSV quality checks for practice datasets."""

import csv


def read_csv(path):
    """Return a header and validated data rows from a UTF-8 CSV file."""
    with open(path, encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle, strict=True)
        header = next(reader, None)
        if not header or any(not name.strip() for name in header):
            raise ValueError("CSV requires a non-empty header with named columns")
        if len(set(header)) != len(header):
            raise ValueError("CSV contains duplicate column names")

        rows = []
        for row in reader:
            if len(row) != len(header):
                raise ValueError(f"Row ending on line {reader.line_num} has {len(row)} fields; expected {len(header)}")
            rows.append(row)
        return header, rows


def summarize(header, rows):
    """Report the column names and row count for validated rows."""
    return {"columns": list(header), "row_count": len(rows)}



def missing_counts(header, rows):
    """Count empty or whitespace-only cells by column; do not treat NA as missing."""
    counts = dict.fromkeys(header, 0)
    for row in rows:
        for name, value in zip(header, row):
            if not value.strip():
                counts[name] += 1
    return counts



def duplicate_count(rows):
    """Count exact duplicate rows beyond the first occurrence."""
    seen = set()
    duplicates = 0
    for row in rows:
        key = tuple(row)
        if key in seen:
            duplicates += 1
        else:
            seen.add(key)
    return duplicates



def invalid_numeric_counts(header, rows, columns):
    """Count nonnumeric and nonfinite populated cells in selected columns."""
    from decimal import Decimal, InvalidOperation

    columns = list(dict.fromkeys(columns))
    index = {name: position for position, name in enumerate(header)}
    unknown = [name for name in columns if name not in index]
    if unknown:
        raise ValueError("Unknown numeric column: " + ", ".join(unknown))

    counts = dict.fromkeys(columns, 0)
    for row in rows:
        for name in columns:
            value = row[index[name]].strip()
            if not value:
                continue
            try:
                if not Decimal(value).is_finite():
                    counts[name] += 1
            except InvalidOperation:
                counts[name] += 1
    return counts



def main(argv=None):
    """Run a JSON quality-report command and return a process exit code."""
    import argparse
    import json
    import sys

    parser = argparse.ArgumentParser(description="Inspect a small CSV dataset")
    parser.add_argument("path", help="UTF-8 CSV file with a header")
    parser.add_argument("--numeric", action="append", default=[], metavar="COLUMN",
                        help="Validate a numeric column; may be repeated")
    args = parser.parse_args(argv)
    try:
        header, rows = read_csv(args.path)
        report = summarize(header, rows)
        report["missing_counts"] = missing_counts(header, rows)
        report["duplicate_rows"] = duplicate_count(rows)
        report["invalid_numeric_counts"] = invalid_numeric_counts(header, rows, args.numeric)
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
