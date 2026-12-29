import csv
import sqlite3
from pathlib import Path

LANDING = Path(__file__).resolve().parent.parent.parent / "data" / "landing"
DT = "dt=20260101"


def load_csv(conn: sqlite3.Connection, table: str) -> None:
    """Load landing/<table>/<DT>/<table>.csv into a table with all-TEXT columns."""
    path = LANDING / table / DT / f"{table}.csv"
    with path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        columns = reader.fieldnames
        rows = [tuple(row[col] for col in columns) for row in reader]
    column_sql = ", ".join(f"{col} TEXT" for col in columns)
    placeholders = ", ".join("?" * len(columns))
    conn.execute(f"CREATE TABLE {table} ({column_sql})")
    conn.executemany(f"INSERT INTO {table} VALUES ({placeholders})", rows)


CHECKS = {
    "items with no header": """
        SELECT COUNT(*) FROM po_item i
        LEFT JOIN po_header h ON i.EBELN = h.EBELN
        WHERE h.EBELN IS NULL""",
    "headers with no vendor": """
        SELECT COUNT(*) FROM po_header h
        LEFT JOIN vendor v ON h.LIFNR = v.LIFNR
        WHERE v.LIFNR IS NULL""",
    "items with no material": """
        SELECT COUNT(*) FROM po_item i
        LEFT JOIN material m ON i.MATNR = m.MATNR
        WHERE m.MATNR IS NULL""",
    "items with no plant": """
        SELECT COUNT(*) FROM po_item i
        LEFT JOIN plant p ON i.WERKS = p.WERKS
        WHERE p.WERKS IS NULL""",
}

if __name__ == "__main__":
    conn = sqlite3.connect(":memory:")
    for table in ["vendor", "material", "plant", "po_header", "po_item"]:
        load_csv(conn, table)
    for name, sql in CHECKS.items():
        print(name, conn.execute(sql).fetchone()[0])