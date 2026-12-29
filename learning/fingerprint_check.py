from pathlib import Path

from generator.run_generator import fingerprint, run

base = Path("data") / "check"
a = {t: fingerprint(p) for t, p in run(42, base / "a", "20260101", "small").items()}
b = {t: fingerprint(p) for t, p in run(42, base / "b", "20260101", "small").items()}
c = {t: fingerprint(p) for t, p in run(43, base / "c", "20260101", "small").items()}

for table in a:
    print(table, "| 42 twice same:", a[table] == b[table], "| 42 vs 43 same:", c[table] == a[table])