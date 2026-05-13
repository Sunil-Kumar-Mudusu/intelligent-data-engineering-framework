import pytest
from pathlib import Path

from idef.lineage_tracker import record_lineage, get_lineage


def test_record_and_retrieve(tmp_path):
    lp = tmp_path / "lineage.jsonl"
    rec = record_lineage("ds-001", "ingestion", ["raw.csv"], ["df"], lineage_path=lp)
    assert rec["dataset_id"] == "ds-001"
    assert rec["step"] == "ingestion"
    records = get_lineage("ds-001", lp)
    assert len(records) == 1


def test_filter_by_dataset_id(tmp_path):
    lp = tmp_path / "lineage.jsonl"
    record_lineage("ds-001", "ingest", ["a.csv"], ["b"], lineage_path=lp)
    record_lineage("ds-002", "ingest", ["c.csv"], ["d"], lineage_path=lp)
    records = get_lineage("ds-001", lp)
    assert len(records) == 1
    assert records[0]["dataset_id"] == "ds-001"


def test_multiple_steps(tmp_path):
    lp = tmp_path / "lineage.jsonl"
    for step in ("ingestion", "validation", "transformation", "quality_check"):
        record_lineage("ds-001", step, ["in"], ["out"], lineage_path=lp)
    records = get_lineage("ds-001", lp)
    assert len(records) == 4
    steps = [r["step"] for r in records]
    assert "ingestion" in steps
    assert "transformation" in steps


def test_empty_lineage(tmp_path):
    lp = tmp_path / "lineage.jsonl"
    records = get_lineage("ds-999", lp)
    assert records == []


def test_record_structure(tmp_path):
    lp = tmp_path / "lineage.jsonl"
    rec = record_lineage("ds-001", "ingest", ["src.csv"], ["df"], {"rows": 100}, lineage_path=lp)
    assert "timestamp" in rec
    assert "inputs" in rec
    assert "outputs" in rec
    assert "metadata" in rec
    assert rec["metadata"]["rows"] == 100


def test_metadata_stored(tmp_path):
    lp = tmp_path / "lineage.jsonl"
    record_lineage("ds-001", "validation", ["df"], ["vdf"], {"score": 95.0}, lineage_path=lp)
    records = get_lineage("ds-001", lp)
    assert records[0]["metadata"]["score"] == 95.0


def test_nonexistent_lineage_file(tmp_path):
    lp = tmp_path / "nonexistent.jsonl"
    records = get_lineage("ds-001", lp)
    assert records == []
