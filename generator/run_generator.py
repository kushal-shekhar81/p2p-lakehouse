import hashlib
import random
import re
from pathlib import Path

import generator.landing_writer as lw
import generator.master_data as md
import generator.purchase_orders as po

MASTER_SEED = 42
EXTRACT_DT = "20260101"

PROFILES = {
    "small": {"vendor": 20,   "material": 20,  "plant": 6, "po_header": 100},
    "full":  {"vendor": 2000, "material": 500, "plant": 6, "po_header": 70000},
}

TABLES = {
    "vendor": (md.generate_vendors, md.VENDOR_FIELDS),
    "material": (md.generate_materials, md.MATERIAL_FIELDS),
    "plant": (md.generate_plants, md.PLANT_FIELDS),
}


def make_rng(master_seed: int, table: str) -> random.Random:
    """Create a random number generator for a specific table."""
    return random.Random(f"{master_seed}-{table}")


def run(master_seed: int, base_dir: Path, dt: str, profile: str) -> dict[str, Path]:
    """Run the generator and return a dict of table names to file paths."""
    if not re.fullmatch(r"\d{8}", dt):
        raise ValueError(f"dt must be YYYYMMDD, got {dt!r}")
    if profile not in PROFILES:
        raise ValueError(f"profile must be one of {list(PROFILES)}, got {profile!r}")

    sizes = PROFILES[profile]
    data = {}      # the "box": table name -> rows
    written = {}   # table name -> file path

    # Belt 1: masters (they need nothing else)
    for table, (generate, fields) in TABLES.items():
        rows = generate(sizes[table], make_rng(master_seed, table))
        data[table] = rows
        written[table] = lw.write_table(rows, table, dt, base_dir, fields)

    # Belt 2: POs (they take vendors, materials, plants out of the box)
    data["po_header"] = po.generate_po_headers(
        sizes["po_header"], data["vendor"], make_rng(master_seed, "po_header")
    )
    written["po_header"] = lw.write_table(
        data["po_header"], "po_header", dt, base_dir, po.PO_HEADER_FIELDS
    )

    data["po_item"] = po.generate_po_items(
        data["po_header"], data["material"], data["plant"], make_rng(master_seed, "po_item")
    )
    written["po_item"] = lw.write_table(
        data["po_item"], "po_item", dt, base_dir, po.PO_ITEM_FIELDS
    )
    return written


def fingerprint(path: Path) -> str:
    """Return the SHA-256 fingerprint of a file's bytes."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent.parent / "data" / "landing"
    for table, path in run(MASTER_SEED, base_dir, EXTRACT_DT, "small").items():
        print(table, fingerprint(path))