"""Validate and profile simple UTF-8 CSV or JSON-array datasets offline."""
import argparse
import csv
import json
import math
from pathlib import Path


def unique_object(pairs):
    result = {}
    for key, val in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = val
    return result


def reject_constant(value):
    raise ValueError(f"Invalid non-finite JSON constant: {value}")


def read_csv(path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f, strict=True)
        columns = next(reader, None)
        if not columns or any(not k.strip() for k in columns):
            raise ValueError("CSV needs a non-empty header with named columns")
        if len(set(columns)) != len(columns):
            raise ValueError("Duplicate CSV header")
        rows = []
        for number, values in enumerate(reader, start=2):
            if len(values) != len(columns):
                raise ValueError(f"CSV record {number} has {len(values)} values; expected {len(columns)}")
            rows.append(dict(zip(columns, values)))
        return columns, rows


def read_json(path):
    source = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_object,
                        parse_constant=reject_constant)
    if not isinstance(source, list) or not all(isinstance(row, dict) for row in source):
        raise ValueError("Expected a JSON array of objects")
    columns = sorted({key for row in source for key in row})
    if any(not key.strip() for key in columns):
        raise ValueError("JSON fields must be named")
    return columns, source


def classify(value):
    if value is None or value == "" or (isinstance(value, str) and not value.strip()):
        return "missing"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, (int, float)):
        return "number" if not isinstance(value, float) or math.isfinite(value) else "nonfinite"
    if isinstance(value, str):
        return "text"
    return "nested"


def profile(path):
    path = Path(path)
    if path.suffix.lower() == ".csv":
        columns, rows = read_csv(path)
    elif path.suffix.lower() == ".json":
        columns, rows = read_json(path)
    else:
        raise ValueError("Expected .csv or .json")
    fields = []
    for name in columns:
        counts = {kind: 0 for kind in ("missing", "number", "boolean", "text", "nested", "nonfinite")}
        for row in rows:
            counts[classify(row.get(name))] += 1
        fields.append({"field": name, "counts": counts})
    return {"format": path.suffix.lower()[1:], "rows": len(rows), "fields": fields}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        result = profile(args.file)
    except (ValueError, OSError, UnicodeError, csv.Error) as e:
        # Do not print input data: errors include structural metadata only.
        print(json.dumps({"ok": False, "error": str(e)}, ensure_ascii=False))
        return 1
    print(json.dumps({"ok": True, **result}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
