import pytest
from pathlib import Path

from idef.ingestion import ingest_csv
from idef.exceptions import IngestionError


def test_ingest_valid_csv(tmp_path):
    f = tmp_path / "data.csv"
    f.write_text("id,name,value\n1,Alice,100\n2,Bob,200\n")
    df, meta = ingest_csv(f)
    assert len(df) == 2
    assert meta["row_count"] == 2
    assert meta["column_count"] == 3
    assert meta["source_name"] == "data"


def test_ingest_metadata_fields(tmp_path):
    f = tmp_path / "test.csv"
    f.write_text("x\n1\n2\n")
    _, meta = ingest_csv(f)
    for field in ("dataset_id", "source_name", "row_count", "column_count",
                  "columns", "ingestion_timestamp", "checksum", "file_size_bytes"):
        assert field in meta


def test_ingest_file_not_found():
    with pytest.raises(IngestionError, match="File not found"):
        ingest_csv("/nonexistent/path/file.csv")


def test_ingest_wrong_extension(tmp_path):
    f = tmp_path / "data.json"
    f.write_text('{"k": "v"}')
    with pytest.raises(IngestionError, match="Expected .csv"):
        ingest_csv(f)


def test_ingest_empty_csv(tmp_path):
    f = tmp_path / "empty.csv"
    f.write_text("id,name\n")
    df, meta = ingest_csv(f)
    assert len(df) == 0
    assert meta["row_count"] == 0
    assert meta["column_count"] == 2


def test_ingest_unique_dataset_ids(tmp_path):
    f = tmp_path / "data.csv"
    f.write_text("x\n1\n")
    _, m1 = ingest_csv(f)
    _, m2 = ingest_csv(f)
    assert m1["dataset_id"] != m2["dataset_id"]


def test_ingest_checksum_stable(tmp_path):
    f = tmp_path / "data.csv"
    f.write_text("a,b\n1,2\n")
    _, m1 = ingest_csv(f)
    _, m2 = ingest_csv(f)
    assert m1["checksum"] == m2["checksum"]


def test_ingest_columns_captured(tmp_path):
    f = tmp_path / "data.csv"
    f.write_text("col_a,col_b,col_c\n1,2,3\n")
    _, meta = ingest_csv(f)
    assert meta["columns"] == ["col_a", "col_b", "col_c"]
