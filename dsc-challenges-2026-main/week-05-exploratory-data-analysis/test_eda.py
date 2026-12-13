"""
test_eda.py — Automated Unit Tests for Week 5 Sprint
Data Science Club (DSC KLE) — KLE Technological University

Run locally:
    pytest test_eda.py -v
"""

from pathlib import Path
import pytest
import pandas as pd
import numpy as np

import eda_tasks

DATA_PATH = Path(__file__).parent / "data" / "healthcare_telemetry.csv"


@pytest.fixture
def telemetry_df():
    assert DATA_PATH.exists(), f"Dataset missing at {DATA_PATH}"
    return pd.read_csv(DATA_PATH)


def test_usn_configured():
    """Verify recruit has configured their university USN."""
    usn = getattr(eda_tasks, "STUDENT_USN", "").strip().upper()
    assert usn, "STUDENT_USN must not be empty"
    assert "XXXX" not in usn, "Replace placeholder '01FEXXXXXXXX' with your real USN"
    assert usn.startswith("01FE"), f"USN should start with '01FE' (got {usn})"


def test_compute_distribution_stats(telemetry_df):
    """Verify calculation of mean, median, std, skewness, and IQR."""
    stats = eda_tasks.compute_distribution_stats(telemetry_df, "heart_rate")

    assert isinstance(stats, dict), "compute_distribution_stats must return a dictionary"
    expected_keys = {"mean", "median", "std", "skewness", "iqr"}
    assert expected_keys.issubset(stats.keys()), f"Missing keys. Expected {expected_keys}, got {stats.keys()}"

    # Verify heart_rate metrics within close tolerances
    assert abs(stats["mean"] - 74.15) <= 0.2, f"Mean expected ~74.15, got {stats['mean']}"
    assert abs(stats["median"] - 73.45) <= 0.2, f"Median expected ~73.45, got {stats['median']}"
    assert abs(stats["std"] - 14.45) <= 0.2, f"Std expected ~14.45, got {stats['std']}"
    assert abs(stats["skewness"] - 3.46) <= 0.2, f"Skewness expected ~3.46, got {stats['skewness']}"
    assert abs(stats["iqr"] - 14.97) <= 0.2, f"IQR expected ~14.97, got {stats['iqr']}"


def test_detect_and_cap_outliers_iqr(telemetry_df):
    """Verify Tukey IQR fence calculation, counting, and winsorization capping."""
    capped_df, outliers_count = eda_tasks.detect_and_cap_outliers_iqr(telemetry_df, "heart_rate", factor=1.5)

    assert isinstance(capped_df, pd.DataFrame), "detect_and_cap_outliers_iqr must return a DataFrame"
    assert isinstance(outliers_count, int), "Outlier count must be an integer"
    assert outliers_count == 5, f"Expected 5 extreme heart rate outliers, got {outliers_count}"

    # Verify no values in capped series exceed the upper or lower fences
    q1 = telemetry_df["heart_rate"].quantile(0.25)
    q3 = telemetry_df["heart_rate"].quantile(0.75)
    iqr = q3 - q1
    lower_fence = q1 - 1.5 * iqr
    upper_fence = q3 + 1.5 * iqr

    assert capped_df["heart_rate"].min() >= lower_fence - 1e-4, "Values below lower fence must be capped"
    assert capped_df["heart_rate"].max() <= upper_fence + 1e-4, "Values above upper fence must be capped"
    assert len(capped_df) == len(telemetry_df), "Row count must remain intact"


def test_calculate_correlation_matrix(telemetry_df):
    """Verify Pearson correlation calculation, symmetry, and diagonal values."""
    cols = ["age", "heart_rate", "systolic_bp", "glucose_level", "outcome_risk"]
    corr = eda_tasks.calculate_correlation_matrix(telemetry_df, cols)

    assert isinstance(corr, pd.DataFrame), "calculate_correlation_matrix must return a DataFrame"
    assert corr.shape == (len(cols), len(cols)), f"Expected shape ({len(cols)}, {len(cols)}), got {corr.shape}"
    assert list(corr.index) == cols, f"Index mismatch: {corr.index}"
    assert list(corr.columns) == cols, f"Columns mismatch: {corr.columns}"

    # Diagonal must be 1.0
    for c in cols:
        assert abs(corr.loc[c, c] - 1.0) < 1e-3, f"Diagonal for {c} must be 1.0"

    # Symmetry: corr(X, Y) == corr(Y, X)
    for i in range(len(cols)):
        for j in range(len(cols)):
            assert abs(corr.iloc[i, j] - corr.iloc[j, i]) < 1e-3, "Correlation matrix must be symmetric"

    # Specific relationship check: age vs systolic_bp is positive
    assert corr.loc["age", "systolic_bp"] > 0.35, "Age and Systolic BP should exhibit positive correlation (>0.35)"
