# Test Results

*Verified run — May 2026.*

## Environment

| Item | Value |
|------|-------|
| Python | 3.14.4 |
| pytest | 9.0.3 |
| Platform | Windows 11 |

## Test suite

```
pytest -v
============================= test session starts =============================
platform win32 -- Python 3.14.4, pytest-9.0.3
collected 59 items

tests/test_audit_logger.py::test_log_and_read PASSED
tests/test_audit_logger.py::test_filter_by_dataset_id PASSED
tests/test_audit_logger.py::test_read_empty_log PASSED
tests/test_audit_logger.py::test_event_fields PASSED
tests/test_audit_logger.py::test_default_actor PASSED
tests/test_audit_logger.py::test_multiple_events_appended PASSED
tests/test_audit_logger.py::test_filter_returns_empty_for_unknown PASSED
tests/test_ingestion.py::test_ingest_valid_csv PASSED
tests/test_ingestion.py::test_ingest_metadata_fields PASSED
tests/test_ingestion.py::test_ingest_file_not_found PASSED
tests/test_ingestion.py::test_ingest_wrong_extension PASSED
tests/test_ingestion.py::test_ingest_empty_csv PASSED
tests/test_ingestion.py::test_ingest_unique_dataset_ids PASSED
tests/test_ingestion.py::test_ingest_checksum_stable PASSED
tests/test_ingestion.py::test_ingest_columns_captured PASSED
tests/test_lineage_tracker.py::test_record_and_retrieve PASSED
tests/test_lineage_tracker.py::test_filter_by_dataset_id PASSED
tests/test_lineage_tracker.py::test_multiple_steps PASSED
tests/test_lineage_tracker.py::test_empty_lineage PASSED
tests/test_lineage_tracker.py::test_record_structure PASSED
tests/test_lineage_tracker.py::test_metadata_stored PASSED
tests/test_lineage_tracker.py::test_nonexistent_lineage_file PASSED
tests/test_metadata_store.py::test_initialize_creates_tables PASSED
tests/test_metadata_store.py::test_store_and_query_metadata PASSED
tests/test_metadata_store.py::test_store_validation PASSED
tests/test_metadata_store.py::test_store_quality PASSED
tests/test_metadata_store.py::test_store_and_query_run PASSED
tests/test_metadata_store.py::test_query_datasets_multiple PASSED
tests/test_metadata_store.py::test_query_runs_empty PASSED
tests/test_metadata_store.py::test_metadata_row_count_stored PASSED
tests/test_pipeline_runner.py::test_pipeline_runs_successfully PASSED
tests/test_pipeline_runner.py::test_pipeline_returns_expected_keys PASSED
tests/test_pipeline_runner.py::test_pipeline_ingestion_metadata PASSED
tests/test_pipeline_runner.py::test_pipeline_creates_audit_log PASSED
tests/test_pipeline_runner.py::test_pipeline_creates_lineage_file PASSED
tests/test_pipeline_runner.py::test_pipeline_invalid_config_raises PASSED
tests/test_quality_engine.py::test_clean_data_passes PASSED
tests/test_quality_engine.py::test_missing_values_detected PASSED
tests/test_quality_engine.py::test_duplicates_detected PASSED
tests/test_quality_engine.py::test_quality_score_is_100_for_clean_data PASSED
tests/test_quality_engine.py::test_quality_score_decreases_with_missing PASSED
tests/test_quality_engine.py::test_column_nulls_reported PASSED
tests/test_quality_engine.py::test_checks_structure PASSED
tests/test_quality_engine.py::test_exceeding_thresholds_fails PASSED
tests/test_transformation.py::test_rename_column PASSED
tests/test_transformation.py::test_rename_missing_column_skipped PASSED
tests/test_transformation.py::test_drop_column PASSED
tests/test_transformation.py::test_derive_column PASSED
tests/test_transformation.py::test_normalize_uppercase PASSED
tests/test_transformation.py::test_normalize_lowercase PASSED
tests/test_transformation.py::test_empty_transformations PASSED
tests/test_validation.py::test_all_checks_pass PASSED
tests/test_validation.py::test_missing_required_column PASSED
tests/test_validation.py::test_invalid_integer_column PASSED
tests/test_validation.py::test_invalid_allowed_value PASSED
tests/test_validation.py::test_score_decreases_on_failure PASSED
tests/test_validation.py::test_empty_schema_config PASSED
tests/test_validation.py::test_valid_float_column PASSED
tests/test_validation.py::test_passed_count_in_result PASSED

59 passed in 0.99s
```

**59 tests — 0 failures — 0 errors**

## Sample pipeline output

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
    checksum   : 6e32a90def7ff637...

[2] Schema Validation
    passed     : True
    score      : 100.0/100
    checks run : 5

[3] Transformation
    rules applied  : 4
    output columns : 9

[4] Data Quality
    passed     : True
    score      : 99.59/100
    missing    : 0.69%
    duplicates : 0 rows

============================================================
  VERIFICATION SUMMARY
============================================================
  Pipeline      : employee_data_pipeline
  Status        : SUCCESS
  Validation    : PASSED (100.0/100)
  Quality Score : 99.59/100 (PASSED)
  Lineage Steps : 4
  Audit Events  : 5
============================================================
```

## Test coverage by module

| Module | Tests | Cases covered |
|--------|-------|---------------|
| ingestion | 8 | valid CSV, missing file, bad extension, empty CSV, unique IDs, stable checksum, columns, file size |
| validation | 8 | all pass, missing column, bad integer, invalid allowed value, score, empty config, float, counts |
| transformation | 7 | rename, missing rename, drop, derive, uppercase, lowercase, empty rules |
| quality_engine | 8 | clean data, missing, duplicates, score=100, score decrease, column nulls, structure, threshold |
| metadata_store | 8 | init, metadata, validation, quality, run, multiple datasets, empty query, row count |
| lineage_tracker | 7 | record, filter, multiple steps, empty, structure, metadata, nonexistent file |
| audit_logger | 7 | log, filter, empty, fields, default actor, multiple, unknown filter |
| pipeline_runner | 6 | success, keys, ingestion metadata, audit log, lineage, invalid config |
