# LEARNING LOG

One entry per day: date, what I learned, one mistake and its fix. Interview material. Repo path: `docs/learning_log.md`.

## 2026-12-24 (Day 1)
- **Learned:** lazy evaluation and how to read `.explain()`; per-table seeded randomness; zero-padded SAP-style keys; writing CSVs with `pathlib` and `csv.DictWriter`.
- **Mistake and fix:** a module-level list was shared between calls, so a function returned 10 rows instead of 5. Fix: create the result list inside the function.
- **Second mistake:** a stray space in a format spec (`: 010d`) produced keys with a leading blank. Fix: remove the space and check key shape with a regex, since `len()` alone would not catch it.

## 2026-12-28 (Day 2)
- **Learned:**
- **Mistake and fix:**