import csv
import json
from pathlib import Path


def csv_to_json(
    csv_path: str,
    json_path: str | None = None,
    *,
    encoding: str = "utf-8",
    indent: int = 2,
) -> list[dict]:
    """Read a CSV file and return its rows as a list of dicts.

    Args:
        csv_path:  Path to the source CSV file.
        json_path: Optional path to write the JSON output.
                   If omitted, no file is written.
        encoding:  File encoding (default: utf-8).
        indent:    JSON indentation level (default: 2).

    Returns:
        A list of dicts, one per CSV row.

    Raises:
        FileNotFoundError: If csv_path does not exist.
        ValueError:        If the CSV file is empty or has no headers.
    """
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    with path.open(encoding=encoding, newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError(f"CSV file is empty or has no headers: {csv_path}")
        rows = list(reader)

    if json_path:
        Path(json_path).write_text(
            json.dumps(rows, indent=indent, ensure_ascii=False),
            encoding=encoding,
        )

    return rows


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python csv_to_json.py <input.csv> [output.json]")
        sys.exit(1)

    output = sys.argv[2] if len(sys.argv) > 2 else None
    data = csv_to_json(sys.argv[1], output)
    if output:
        print(f"Wrote {len(data)} records to {output}")
    else:
        print(json.dumps(data, indent=2))
