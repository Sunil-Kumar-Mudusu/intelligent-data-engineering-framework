import pytest
import yaml
from pathlib import Path

from idef.pipeline_runner import run_pipeline


@pytest.fixture
def artifacts(tmp_path):
    config = {
        "pipeline": {"name": "test_pipeline", "version": "1.0"},
        "schema": {
            "required_columns": ["id", "value"],
            "column_types": {"id": "integer"},
            "allowed_values": {},
        },
        "transformations": [
            {"type": "normalize_column", "column": "value", "operation": "uppercase"},
        ],
        "quality": {"max_missing_pct": 50.0, "max_duplicate_pct": 50.0},
    }
    cfg = tmp_path / "config.yaml"
    cfg.write_text(yaml.dump(config))

    csv = tmp_path / "data.csv"
    csv.write_text("id,value\n1,alpha\n2,beta\n3,gamma\n")

    return cfg, csv, tmp_path / "run.db", tmp_path / "audit.jsonl", tmp_path / "lineage.jsonl"


def test_pipeline_runs_successfully(artifacts):
    cfg, csv, db, log, lineage = artifacts
    summary = run_pipeline(cfg, csv, db_path=db, lineage_path=lineage, log_path=log)
    assert summary["status"] == "success"


def test_pipeline_returns_expected_keys(artifacts):
    cfg, csv, db, log, lineage = artifacts
    summary = run_pipeline(cfg, csv, db_path=db, lineage_path=lineage, log_path=log)
    assert "run_id" in summary
    assert "stages" in summary
    assert "pipeline_name" in summary
    assert summary["pipeline_name"] == "test_pipeline"


def test_pipeline_ingestion_metadata(artifacts):
    cfg, csv, db, log, lineage = artifacts
    summary = run_pipeline(cfg, csv, db_path=db, lineage_path=lineage, log_path=log)
    ing = summary["stages"]["ingestion"]
    assert ing["rows"] == 3
    assert ing["columns"] == 2


def test_pipeline_creates_audit_log(artifacts):
    cfg, csv, db, log, lineage = artifacts
    run_pipeline(cfg, csv, db_path=db, lineage_path=lineage, log_path=log)
    assert log.exists()
    events = [line for line in log.read_text().strip().split("\n") if line]
    assert len(events) >= 5


def test_pipeline_creates_lineage_file(artifacts):
    cfg, csv, db, log, lineage = artifacts
    run_pipeline(cfg, csv, db_path=db, lineage_path=lineage, log_path=log)
    assert lineage.exists()
    steps = [line for line in lineage.read_text().strip().split("\n") if line]
    assert len(steps) == 4


def test_pipeline_invalid_config_raises(tmp_path):
    with pytest.raises(Exception):
        run_pipeline(
            tmp_path / "missing.yaml",
            tmp_path / "data.csv",
            db_path=tmp_path / "db.db",
            lineage_path=tmp_path / "lineage.jsonl",
            log_path=tmp_path / "log.jsonl",
        )
