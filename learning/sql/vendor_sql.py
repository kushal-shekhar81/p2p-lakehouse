import sqlite3
from pathlib import Path
import csv
#from generator.master_data import VENDOR_FIELDS

def load_vendors(conn: sqlite3.Connection, csv_path: Path) -> None:

    VENDOR_FIELDS = ["MANDT", "LIFNR", "NAME1", "LAND1", "ORT01", "ZTERM", "ERDAT"]
    
    vendor_list = []
    
    columns = ", ".join(f"{col} TEXT" for col in VENDOR_FIELDS)
    create_sql = f"CREATE TABLE vendor ({columns})"
    conn.execute(create_sql)

    for col in conn.execute("PRAGMA table_info(vendor)"):
        print(col)

    with csv_path.open("r", newline="", encoding="utf-8") as f:
        full = csv.DictReader(f)

        for row in full:
            vendor_list.append(tuple(row[col] for col in VENDOR_FIELDS))
    print(vendor_list[0])
    placeholder = ", ".join("?"*len(VENDOR_FIELDS))
    conn.executemany(f"INSERT INTO vendor VALUES ({placeholder})", vendor_list)

    print(conn.execute("SELECT COUNT(*) FROM vendor").fetchone()[0])
    print(conn.execute("SELECT MIN(LIFNR) FROM vendor").fetchone()[0])
    

if __name__ == "__main__":
    
    file_path = Path(__file__).resolve().parent.parent.parent / "data" / "landing" / "vendor" / "dt=20260101" / "vendor.csv"

    connection = sqlite3.connect(":memory:")
    load_vendors(connection, file_path)

    print("")
    print("Vendors per country: ")
    for cty in connection.execute("SELECT LAND1, COUNT(LAND1) FROM vendor GROUP BY LAND1"):
        print(cty)
    
    print("")
    print("Vendors per country and ZTERM: ")
    for cty in connection.execute("SELECT LAND1, ZTERM, COUNT(LAND1) FROM vendor GROUP BY LAND1, ZTERM ORDER BY LAND1"):
        print(cty)

    print("")
    print("Filtered query: ")
    for cty in connection.execute("SELECT LAND1, ZTERM, COUNT(LAND1) FROM vendor GROUP BY LAND1, ZTERM HAVING count(LAND1)<160 ORDER BY LAND1"):
        print(cty)