import pytest
from pathlib import Path

from idef.audit_logger import log_event, read_events


def test_log_and_read(tmp_path):
    lp = tmp_path / "audit.jsonl"
    event = log_event("ingest", "ds-001", "success", "CSV loaded", log_path=lp)
    assert event["action"] == "ingest"
    events = read_events(log_path=lp)
    assert len(events) == 1


def test_filter_by_dataset_id(tmp_path):
    lp = tmp_path / "audit.jsonl"
    log_event("ingest", "ds-001", "success", "a", log_path=lp)
    log_event("ingest", "ds-002", "success", "b", log_path=lp)
    events = read_events(dataset_id="ds-001", log_path=lp)
    assert len(events) == 1
    assert events[0]["dataset_id"] == "ds-001"


def test_read_empty_log(tmp_path):
    lp = tmp_path / "audit.jsonl"
    assert read_events(log_path=lp) == []


def test_event_fields(tmp_path):
    lp = tmp_path / "audit.jsonl"
    event = log_event("validate", "ds-001", "success", "all clear", actor="test-actor", log_path=lp)
    assert "timestamp" in event
    assert event["actor"] == "test-actor"
    assert event["status"] == "success"
    assert event["detail"] == "all clear"


def test_default_actor(tmp_path):
    lp = tmp_path / "audit.jsonl"
    event = log_event("quality", "ds-001", "success", "score 95", log_path=lp)
    assert event["actor"] == "idef-pipeline"


def test_multiple_events_appended(tmp_path):
    lp = tmp_path / "audit.jsonl"
    log_event("a1", "ds-001", "success", "step 1", log_path=lp)
    log_event("a2", "ds-001", "success", "step 2", log_path=lp)
    log_event("a3", "ds-002", "success", "step 3", log_path=lp)
    all_events = read_events(log_path=lp)
    assert len(all_events) == 3


def test_filter_returns_empty_for_unknown(tmp_path):
    lp = tmp_path / "audit.jsonl"
    log_event("ingest", "ds-001", "success", "r", log_path=lp)
    events = read_events(dataset_id="ds-xyz", log_path=lp)
    assert events == []
