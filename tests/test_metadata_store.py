import pytest
from pathlib import Path

from idef.metadata_store import (
    initialize_store,
    store_metadata,
    store_validation,
    store_quality,
    store_run,
    query_runs,
    query_datasets,
)

SAMPLE_METADATA = {
    "dataset_id": "ds-001",
    "source_name": "test_data",
    "row_count": 100,
    "column_count": 5,
    "checksum": "abc123",
    "ingestion_timestamp": "2025-02-01T12:00:00Z",
}


@pytest.fixture
def db(tmp_path):
    db_path = tmp_path / "test.db"
    initialize_store(db_path)
    return db_path


def test_initialize_creates_tables(db):
    assert db.exists()


def test_store_and_query_metadata(db):
    store_metadata(SAMPLE_METADATA, db)
    datasets = query_datasets(db)
    assert len(datasets) == 1
    assert datasets[0]["source_name"] == "test_data"


def test_store_validation(db):
    store_validation("ds-001", {"passed": True, "score": 95.0, "checks": []}, db)


def test_store_quality(db):
    store_quality("ds-001", {"quality_score": 88.0, "passed": True}, db)


def test_store_and_query_run(db):
    summary = {
        "pipeline_name": "test_pipe", "dataset_id": "ds-001",
        "source_name": "test", "status": "success",
    }
    store_run("run-001", summary, db)
    runs = query_runs(db)
    assert len(runs) == 1
    assert runs[0]["status"] == "success"


def test_query_datasets_multiple(db):
    for i in range(3):
        meta = {**SAMPLE_METADATA, "dataset_id": f"ds-00{i}", "source_name": f"src_{i}"}
        store_metadata(meta, db)
    datasets = query_datasets(db)
    assert len(datasets) == 3


def test_query_runs_empty(db):
    runs = query_runs(db)
    assert runs == []


def test_metadata_row_count_stored(db):
    store_metadata(SAMPLE_METADATA, db)
    datasets = query_datasets(db)
    assert datasets[0]["row_count"] == 100
