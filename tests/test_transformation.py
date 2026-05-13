import pytest
import pandas as pd

from idef.transformation import apply_transformations


def make_df():
    return pd.DataFrame({
        "first_name": ["Alice", "Bob"],
        "last_name": ["Smith", "Jones"],
        "region": ["north", "south"],
        "score": [85, 90],
    })


def test_rename_column():
    config = {"transformations": [{"type": "rename_column", "from": "first_name", "to": "given_name"}]}
    df, log = apply_transformations(make_df(), config)
    assert "given_name" in df.columns
    assert "first_name" not in df.columns
    assert log[0]["status"] == "applied"


def test_rename_missing_column_skipped():
    config = {"transformations": [{"type": "rename_column", "from": "nonexistent", "to": "x"}]}
    df, log = apply_transformations(make_df(), config)
    assert log[0]["status"] == "skipped"


def test_drop_column():
    config = {"transformations": [{"type": "drop_column", "column": "score"}]}
    df, log = apply_transformations(make_df(), config)
    assert "score" not in df.columns
    assert log[0]["status"] == "applied"


def test_derive_column():
    config = {"transformations": [
        {"type": "derive_column", "name": "full_name", "columns": ["first_name", "last_name"], "separator": " "}
    ]}
    df, log = apply_transformations(make_df(), config)
    assert "full_name" in df.columns
    assert df["full_name"].iloc[0] == "Alice Smith"
    assert log[0]["status"] == "applied"


def test_normalize_uppercase():
    config = {"transformations": [{"type": "normalize_column", "column": "region", "operation": "uppercase"}]}
    df, log = apply_transformations(make_df(), config)
    assert df["region"].iloc[0] == "NORTH"


def test_normalize_lowercase():
    df = pd.DataFrame({"STATUS": ["ACTIVE", "INACTIVE"]})
    config = {"transformations": [{"type": "normalize_column", "column": "STATUS", "operation": "lowercase"}]}
    result, log = apply_transformations(df, config)
    assert result["STATUS"].iloc[0] == "active"


def test_empty_transformations():
    config = {"transformations": []}
    df, log = apply_transformations(make_df(), config)
    assert list(df.columns) == list(make_df().columns)
    assert len(log) == 0
