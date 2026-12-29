# LEARNING LOG

One entry per day: date, what I learned, one mistake and its fix. Interview material. Repo path: `docs/learning_log.md`.

## 2026-12-24 (Day 1)
- **Learned:** lazy evaluation and how to read `.explain()`; per-table seeded randomness; zero-padded SAP-style keys; writing CSVs with `pathlib` and `csv.DictWriter`.
- **Mistake and fix:** a module-level list was shared between calls, so a function returned 10 rows instead of 5. Fix: create the result list inside the function.
- **Second mistake:** a stray space in a format spec (`: 010d`) produced keys with a leading blank. Fix: remove the space and check key shape with a regex, since `len()` alone would not catch it.

## 2026-12-28 (Day 2)
- **Learned:** reading a CSV into a dict keyed by ID; `sqlite3` (load a table, `GROUP BY`, `HAVING`, `LEFT JOIN`); `COUNT(column)` vs `COUNT(*)` after a `LEFT JOIN`; building SQL text from a field list; dates with `timedelta`; padding with `:05d`; foreign keys by choosing from existing keys; dict of lists with `setdefault`; two-stage generation (masters, then PO header and items); anti-join to find orphans.
- **Mistake and fix:** `tuple(row)` on a dict gave the column names, not the values. All 2000 rows loaded with no error and `COUNT(*)` said 2000, but every row was the header repeated. Fix: `tuple(row[col] for col in FIELDS)`. A count only proves how many rows, not what is in them.
- **Second mistake:** `all(dict) == all(dict)` printed True and checked nothing, because `all` only looks at keys. Fix: compare each item with its header, and break the data once to see the check fail.