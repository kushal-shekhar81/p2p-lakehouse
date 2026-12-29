from pathlib import Path
import csv


def write_table(rows: list[dict], table: str, dt: str, base_dir: Path, fieldnames: list[str]) -> Path:
    """Write rows to <base_dir>/<table>/dt=<dt>/<table>.csv and return the path."""

    if not rows:
        raise ValueError(f"No rows to write for table {table}")

    expected = set(fieldnames)
    for row in rows:
        if set(row) != expected:
            raise ValueError(f"Row keys do not match the fields for table {table}: {row}")

    target_dir = base_dir/table/f"dt={dt}"
    file_path = target_dir/f"{table}.csv"

    target_dir.mkdir(parents=True, exist_ok=True)

    with file_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    return file_path


if __name__ == "__main__":
    base = Path(__file__).resolve().parent.parent / "data" / "landing"
    rows = [{"MANDT": "100", "LIFNR": "0000001000"}, {"MANDT": "100", "LIFNR": "0000001001"}]
    fieldnames = ["MANDT", "LIFNR"]
    out = write_table(rows, "vendor_test", "20261224", base, fieldnames)
    print(out)
    write_table(rows, "vendor_test", "20261224", base, fieldnames)
    print(len(out.read_text(encoding="utf-8").splitlines()))