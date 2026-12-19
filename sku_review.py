"""Offline inventory export comparison. Python 3.9+, standard library only."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def inventory(path, key):
    counts = Counter()
    blanks = []
    with path.open(encoding="utf-8-sig", newline="") as f:
        head = f.readline()
        f.seek(0)
        dialect = "excel" if next(csv.reader([head]), []) == [key] or not head else csv.Sniffer().sniff(head, delimiters=",;\t")
        rows = csv.reader(f, dialect, strict=True)
        headers = next(rows, [])
        if headers.count(key) != 1:
            raise ValueError(f"{path.name}: expected one {key!r} column")
        index = headers.index(key)
        for number, row in enumerate(rows, 2):
            if not row and len(headers) == 1:
                row = [""]
            if len(row) != len(headers):
                raise ValueError(f"{path.name}: inconsistent field count at record {number}")
            sku = row[index].strip()
            if sku:
                counts[sku] += 1
            else:
                blanks.append(number)
    return counts, blanks


def compare(before, after, key="SKU", after_key=None):
    a, left = inventory(before, key)
    b, right = inventory(after, after_key or key)
    return {
        "added": sorted(b.keys() - a.keys()),
        "missing": sorted(a.keys() - b.keys()),
        "duplicates_before": {k: n for k, n in a.items() if n > 1},
        "duplicates_after": {k: n for k, n in b.items() if n > 1},
        "blank_records_before": left,
        "blank_records_after": right,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--key", default="SKU")
    parser.add_argument("--after-key", help="Override the identifier header in the second export")
    args = parser.parse_args()
    try:
        report = compare(args.before, args.after, args.key, args.after_key)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, ensure_ascii=False))
