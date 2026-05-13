import pytest
import pandas as pd

from idef.quality_engine import run_quality_checks

BASE_CONFIG = {"quality": {"max_missing_pct": 10.0, "max_duplicate_pct": 5.0}}


def test_clean_data_passes():
    df = pd.DataFrame({"id": [1, 2, 3], "name": ["A", "B", "C"], "val": [1.0, 2.0, 3.0]})
    result = run_quality_checks(df, BASE_CONFIG)
    assert result["passed"] is True
    assert result["missing_pct"] == 0.0
    assert result["duplicate_count"] == 0


def test_missing_values_detected():
    df = pd.DataFrame({"id": [1, 2, 3], "val": [1.0, None, 3.0]})
    result = run_quality_checks(df, BASE_CONFIG)
    assert result["missing_cells"] == 1
    assert result["missing_pct"] > 0


def test_duplicates_detected():
    df = pd.DataFrame({"id": [1, 1, 2], "name": ["A", "A", "B"]})
    result = run_quality_checks(df, BASE_CONFIG)
    assert result["duplicate_count"] == 1
    assert result["duplicate_pct"] > 0


def test_quality_score_is_100_for_clean_data():
    df = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
    result = run_quality_checks(df, BASE_CONFIG)
    assert result["quality_score"] == 100.0


def test_quality_score_decreases_with_missing():
    df_clean = pd.DataFrame({"a": [1.0, 2.0, 3.0]})
    df_missing = pd.DataFrame({"a": [1.0, None, None]})
    r_clean = run_quality_checks(df_clean, BASE_CONFIG)
    r_missing = run_quality_checks(df_missing, BASE_CONFIG)
    assert r_missing["quality_score"] < r_clean["quality_score"]


def test_column_nulls_reported():
    df = pd.DataFrame({"x": [1, None, 3], "y": [None, None, 3]})
    result = run_quality_checks(df, BASE_CONFIG)
    assert "x" in result["column_nulls"]
    assert "y" in result["column_nulls"]
    assert result["column_nulls"]["y"] == 2


def test_checks_structure():
    df = pd.DataFrame({"a": [1, 2]})
    result = run_quality_checks(df, BASE_CONFIG)
    assert "checks" in result
    check_names = [c["check"] for c in result["checks"]]
    assert "missing_values" in check_names
    assert "duplicate_rows" in check_names


def test_exceeding_thresholds_fails():
    df = pd.DataFrame({"a": [1, 1, 1, 1], "b": [None, None, None, None]})
    config = {"quality": {"max_missing_pct": 10.0, "max_duplicate_pct": 5.0}}
    result = run_quality_checks(df, config)
    assert result["passed"] is False
