"""
test_wrangling.py — Automated Unit Tests for Week 3 Sprint
Data Science Club (DSC KLE) — KLE Technological University

Run locally:
    pytest test_wrangling.py -v
"""

from pathlib import Path
import pytest
import pandas as pd
import numpy as np

import wrangling_tasks

DATA_PATH = Path(__file__).parent / "data" / "telemetry_raw.csv"


@pytest.fixture
def raw_df():
    assert DATA_PATH.exists(), f"Raw telemetry dataset missing at {DATA_PATH}"
    return pd.read_csv(DATA_PATH)


def test_usn_configured():
    """Verify recruit has configured their valid university USN."""
    usn = getattr(wrangling_tasks, "STUDENT_USN", "").strip().upper()
    assert usn, "STUDENT_USN must not be empty"
    assert "XXXX" not in usn, "Replace placeholder '01FEXXXXXXXX' with your real USN"
    assert usn.startswith("01FE"), f"USN should start with '01FE' (got {usn})"


def test_optimize_memory(raw_df):
    """Verify memory downcasting and percentage calculation (>=40% reduction)."""
    df_opt, pct = wrangling_tasks.optimize_memory(raw_df)
    
    assert isinstance(df_opt, pd.DataFrame), "optimize_memory must return a DataFrame"
    assert isinstance(pct, (int, float)), "Memory reduction must be a numeric percentage"
    assert len(df_opt) == len(raw_df), "Row count must remain identical"
    assert pct >= 40.0, f"Expected at least 40% memory reduction, got {pct:.2f}%"

    # Dtype verifications
    assert str(df_opt["temperature"].dtype) == "float32", "temperature must be float32"
    assert str(df_opt["voltage"].dtype) == "float32", "voltage must be float32"
    assert str(df_opt["error_code"].dtype) == "int16", "error_code must be int16"
    assert str(df_opt["status"].dtype) == "category", "status must be converted to category"
    assert str(df_opt["operating_mode"].dtype) == "category", "operating_mode must be converted to category"


def test_clean_and_impute(raw_df):
    """Verify deduplication, timestamp parsing, status normalization, and missing value imputation."""
    cleaned = wrangling_tasks.clean_and_impute(raw_df)

    assert isinstance(cleaned, pd.DataFrame), "clean_and_impute must return a DataFrame"
    
    # Check deduplication
    assert len(cleaned) == 1000, f"Expected 1000 rows after dropping duplicates, got {len(cleaned)}"
    assert cleaned.duplicated().sum() == 0, "Duplicate rows must be eliminated"

    # Check timestamp dtype
    assert pd.api.types.is_datetime64_any_dtype(cleaned["timestamp"]), "timestamp must be parsed to datetime64"

    # Check status normalization
    assert set(cleaned["status"].unique()).issubset({"ONLINE", "OFFLINE", "STANDBY", "ERROR"}), (
        f"Status values must be uppercase, got: {cleaned['status'].unique()}"
    )

    # Check imputation (0 missing values)
    assert cleaned["temperature"].isna().sum() == 0, "All missing temperature values must be imputed"
    assert cleaned["voltage"].isna().sum() == 0, "All missing voltage values must be imputed"
    assert cleaned.isna().sum().sum() == 0, "Cleaned dataset must contain 0 missing values across all columns"


def test_build_device_pivot(raw_df):
    """Verify pivot table construction, dimensions, index/columns, and aggregation."""
    cleaned = wrangling_tasks.clean_and_impute(raw_df)
    pivot = wrangling_tasks.build_device_pivot(cleaned)

    assert isinstance(pivot, pd.DataFrame), "build_device_pivot must return a DataFrame"
    assert pivot.isna().sum().sum() == 0, "Pivot table should have no NaN values (filled with 0.0)"

    # Check index and columns
    expected_modes = {"ECO", "IDLE", "PERFORMANCE"}
    assert set(pivot.index).issubset(expected_modes), f"Index must be operating modes, got: {pivot.index}"
    
    expected_statuses = {"ONLINE", "OFFLINE", "STANDBY", "ERROR"}
    assert set(pivot.columns).issubset(expected_statuses), f"Columns must be statuses, got: {pivot.columns}"

    # Verify realistic temperatures
    assert (pivot.values >= 0.0).all(), "All aggregated temperatures must be non-negative"
    assert (pivot.values <= 120.0).all(), "Aggregated temperatures must be realistic (<120 C)"
