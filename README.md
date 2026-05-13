# Intelligent Data Engineering Framework

A production-style reference implementation of the framework published in:

> **Mudusu, S. K.** (2025). Intelligent Data Engineering Framework.
> *ISCSITR International Journal of Data Engineering (ISCSITR-IJDE)*, Vol. 1, Issue 1.
> https://iscsitr.in/index.php/ISCSITR-IJDE/article/view/ISCSITR-IJDE_2025_06_01_01

**Origin note:** This framework was originally conceptualized in February 2025 and
later formalized as a GitHub reference implementation based on the published article.

---

## What this demonstrates

- CSV data ingestion with checksum and metadata capture
- YAML-driven schema validation with required columns, type checks, and allowed-value enforcement
- Configurable data transformation pipeline: rename, drop, derive, normalize, and cast
- Data quality assessment: completeness, uniqueness, and composite quality scoring
- Immutable JSONL lineage tracking across every pipeline stage
- Structured audit logging with actor, action, status, and detail fields
- SQLite-backed metadata store for reproducible pipeline runs
- Orchestrated end-to-end pipeline runner with verification summary

---

## Architecture overview

```
sample_input.csv
      │
      ▼
 [1] Ingestion        ── checksum, dataset ID, row/column metadata
      │
      ▼
 [2] Validation       ── required columns, type checks, allowed values
      │
      ▼
 [3] Transformation   ── rename, derive, normalize, drop, cast
      │
      ▼
 [4] Quality Engine   ── missing values, duplicates, quality score
      │
      ▼
 [5] Lineage Tracker  ── JSONL record per stage
      │
      ▼
 [6] Audit Logger     ── immutable JSONL event log
      │
      ▼
 [7] Metadata Store   ── SQLite: metadata, validation, quality, runs
      │
      ▼
 [8] Pipeline Runner  ── orchestration + verification summary
```

---

## Installation

```bash
git clone https://github.com/Sunil-Kumar-Mudusu/intelligent-data-engineering-framework.git
cd intelligent-data-engineering-framework
pip install -r requirements.txt
pip install -e .
```

---

## Quick start

```bash
python examples/sample_pipeline.py
```

---

## Example output

```
============================================================
  Intelligent Data Engineering Framework — Pipeline Run
============================================================

  Pipeline   : employee_data_pipeline
  Run ID     : <uuid>
  Dataset ID : <uuid>
  Source     : sample_input

[1] Ingestion
    rows       : 16
    columns    : 8
    checksum   : <sha256-prefix>...

[2] Schema Validation
    passed     : True
    score      : 100.0/100
    checks run : 5

[3] Transformation
    rules applied  : 4
    output columns : 9

[4] Data Quality
    passed     : False
    score      : 93.75/100
    missing    : 0.78%
    duplicates : 1 rows

============================================================
  VERIFICATION SUMMARY
============================================================
  Pipeline      : employee_data_pipeline
  Status        : SUCCESS
  Validation    : PASSED (100.0/100)
  Quality Score : 93.75/100 (WARNINGS)
  Lineage Steps : 4
  Audit Events  : 5
============================================================
```

---

## Test command

```bash
pytest -q
```

---

## Verification checklist

- [x] All modules implemented and importable
- [x] All tests pass (`pytest -q`)
- [x] End-to-end pipeline runs without error
- [x] Schema validation correctly detects missing and invalid values
- [x] Transformations rename, derive, and normalize columns
- [x] Quality engine detects missing values and duplicates
- [x] Lineage JSONL records one entry per pipeline stage
- [x] Audit log is written and queryable
- [x] SQLite metadata store persists all results

---

## License

MIT License — Copyright (c) 2025 Sunil Kumar Mudusu

---

## Citation

Mudusu, S. K. (2025). Intelligent Data Engineering Framework.
*ISCSITR International Journal of Data Engineering (ISCSITR-IJDE)*, Vol. 1, Issue 1.
https://iscsitr.in/index.php/ISCSITR-IJDE/article/view/ISCSITR-IJDE_2025_06_01_01
