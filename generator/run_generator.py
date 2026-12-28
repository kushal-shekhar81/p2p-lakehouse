import hashlib
from pathlib import Path
import generator.master_data as md
import generator.landing_writer as lw
import random
import re

MASTER_SEED = 42
EXTRACT_DT = "20260101"

TABLES = {
    "vendor": (md.generate_vendors, 2000, md.VENDOR_FIELDS),
    "material": (md.generate_materials, 500, md.MATERIAL_FIELDS),
    "plant": (md.generate_plants, 6, md.PLANT_FIELDS)
}

def make_rng(master_seed: int, table: str) -> random.Random:
    """Create a random number generator for a specific table."""
    return random.Random(f"{MASTER_SEED}-{table}")

def run(master_seed: int, base_dir: Path, dt: str) -> dict[str, Path]:
    """Run the generator and return a dict of table names to file paths."""
    if not re.fullmatch(r"\d{8}", dt):
        raise ValueError(f"dt must be YYYYMMDD, got {dt!r}")

    written = {}

    for table, (generate, n, fields) in TABLES.items():
        rows = generate(n, make_rng(master_seed, table))
        written[table] = lw.write_table(rows, table, dt, base_dir, fields)
    return written

def fingerprint(path: Path) -> str:
    """Return the SHA-256 fingerprint of a file's bytes."""
    return hashlib.sha256(path.read_bytes()).hexdigest()

if __name__ == "__main__":
    
    base_dir = Path(__file__).resolve().parent.parent / "data" / "landing"
    for table, path in run(MASTER_SEED, base_dir, EXTRACT_DT).items():
        print(table, fingerprint(path))
