# Architecture

## Pipeline stages

| Stage | Module | Responsibility |
|-------|--------|----------------|
| 1 | `ingestion.py` | Load CSV, validate extension, generate dataset ID and checksum |
| 2 | `validation.py` | Enforce schema: required columns, data types, allowed values |
| 3 | `transformation.py` | Apply YAML-configured rules: rename, derive, normalize, cast |
| 4 | `quality_engine.py` | Measure completeness, uniqueness, and composite quality score |
| 5 | `lineage_tracker.py` | Write JSONL lineage record per pipeline step |
| 6 | `audit_logger.py` | Write immutable JSONL audit event per stage |
| 7 | `metadata_store.py` | Persist metadata, validation, and quality results to SQLite |
| 8 | `pipeline_runner.py` | Orchestrate all stages; return structured execution summary |

## Design principles

- **Stateless modules** — each function takes inputs and returns plain dicts or DataFrames; no global state
- **Config-driven** — pipeline behaviour is controlled entirely by `pipeline_config.yaml`
- **Reproducibility** — SHA-256 checksum and full metadata stored per run
- **Auditability** — every stage writes a timestamped event to the JSONL audit log
- **Lineage** — every stage records inputs, outputs, and metadata for downstream tracing
