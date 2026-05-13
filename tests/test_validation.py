import pytest
import pandas as pd

from idef.validation import validate_schema

BASE_CONFIG = {
    "schema": {
        "required_columns": ["id", "name", "status"],
        "column_types": {"id": "integer"},
        "allowed_values": {"status": ["active", "inactive"]},
    }
}


def make_df(**kwargs):
    defaults = {"id": [1, 2, 3], "name": ["Alice", "Bob", "Carol"], "status": ["active", "inactive", "active"]}
    defaults.update(kwargs)
    return pd.DataFrame(defaults)


def test_all_checks_pass():
    result = validate_schema(make_df(), BASE_CONFIG)
    assert result["passed"] is True
    assert result["score"] == 100.0


def test_missing_required_column():
    df = pd.DataFrame({"id": [1, 2], "name": ["A", "B"]})  # missing status
    result = validate_schema(df, BASE_CONFIG)
    assert result["passed"] is False
    checks = {c["check"]: c["passed"] for c in result["checks"]}
    assert checks["required_columns"] is False


def test_invalid_integer_column():
    df = make_df(id=["a", "b", "c"])
    result = validate_schema(df, BASE_CONFIG)
    assert result["passed"] is False


def test_invalid_allowed_value():
    df = make_df(status=["active", "pending", "active"])
    result = validate_schema(df, BASE_CONFIG)
    assert result["passed"] is False
    checks = {c["check"]: c["passed"] for c in result["checks"]}
    assert checks["allowed_values_status"] is False


def test_score_decreases_on_failure():
    df = make_df(status=["active", "unknown", "active"])
    result = validate_schema(df, BASE_CONFIG)
    assert result["score"] < 100.0


def test_empty_schema_config():
    df = make_df()
    result = validate_schema(df, {"schema": {}})
    assert result["passed"] is True
    assert result["score"] == 100.0


def test_valid_float_column():
    config = {"schema": {"required_columns": [], "column_types": {"salary": "float"}, "allowed_values": {}}}
    df = pd.DataFrame({"salary": [1000.0, 2000.5, 3000.0]})
    result = validate_schema(df, config)
    assert result["passed"] is True


def test_passed_count_in_result():
    result = validate_schema(make_df(), BASE_CONFIG)
    assert result["passed_count"] == result["total_checks"]
