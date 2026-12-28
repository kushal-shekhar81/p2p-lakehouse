from pathlib import Path
import csv

def load_vendors_by_country(path: Path, country: str) -> dict[str, dict]:
    """Return {LIFNR: row} for vendors in the given country."""

    file_path = path
    res = {}
    with file_path.open("r", newline="", encoding = "utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["LAND1"] == country:
                res[row["LIFNR"]] = row

    return res


if __name__ == "__main__":
    
    file_path = Path(__file__).resolve().parent.parent / "data" / "landing" / "vendor" / "dt=20260101" / "vendor.csv"
    result = load_vendors_by_country(file_path, "IT")
    print(len(result))
    print(type(result))
    print(next(iter(result)))