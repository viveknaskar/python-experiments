# Flattens nested JSON and saves it as a CSV file
#
# python convert_json_to_csv.py                        (converts sample.json)
# python convert_json_to_csv.py input.json output.csv

import argparse
import json
from pathlib import Path

import pandas as pd

SAMPLE = Path(__file__).parent / "sample.json"


def flatten_json(value, parent_key="", sep="_"):
    """Flatten nested JSON, e.g. {"a": {"b": [1]}} becomes {"a_b_0": 1}."""
    if isinstance(value, dict):
        pairs = value.items()
    elif isinstance(value, list):
        pairs = enumerate(value)
    else:
        # A plain value with no key of its own goes in a column called "value"
        return {parent_key or "value": value}

    items = {}
    for key, child in pairs:
        new_key = f"{parent_key}{sep}{key}" if parent_key else str(key)
        items.update(flatten_json(child, new_key, sep))
    return items


def json_to_csv(json_string, output_csv):
    """Convert a JSON string to a CSV file, with one row per top-level item."""
    data = json.loads(json_string)
    if not isinstance(data, list):
        data = [data]

    df = pd.DataFrame([flatten_json(item) for item in data])
    df.to_csv(output_csv, index=False)


def main():
    parser = argparse.ArgumentParser(description="Convert a JSON file to CSV.")
    parser.add_argument("input", nargs="?", default=SAMPLE, help="JSON file to read (default: sample.json)")
    parser.add_argument("output", nargs="?", default="data.csv", help="CSV file to write (default: data.csv)")
    args = parser.parse_args()

    try:
        # utf-8-sig also reads files that start with a byte order mark
        json_string = Path(args.input).read_text(encoding="utf-8-sig")
        json_to_csv(json_string, args.output)
    except json.JSONDecodeError as e:
        parser.exit(1, f"{args.input} is not valid JSON: {e}\n")
    except OSError as e:
        parser.exit(1, f"{e}\n")

    print(f"Saved {args.output}")


if __name__ == "__main__":
    main()
