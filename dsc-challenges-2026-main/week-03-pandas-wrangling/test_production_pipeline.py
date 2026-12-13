"""
Tests for the production-scale Week 3 pipeline.
These tests do not require pyarrow; the Parquet writer is checked separately
when the full dependency set is installed.
"""

from pathlib import Path

import pandas as pd

from production_pipeline import (
    clean_and_impute_ecommerce,
    ingest_raw_dataset,
    monthly_customer_retention,
    optimize_memory,
    reshape_and_pivot,
)

DATA_PATH = Path(__file__).parent / "data" / "ecommerce_raw_200k.csv"


def test_raw_dataset_has_200k_plus_rows():
    raw = ingest_raw_dataset(DATA_PATH)
    assert len(raw) >= 200_000


def test_cleaning_removes_corruption_and_imputes_numeric_values():
    raw = ingest_raw_dataset(DATA_PATH)
    cleaned = clean_and_impute_ecommerce(raw)

    assert pd.api.types.is_datetime64_any_dtype(cleaned["timestamp"])
    assert cleaned.duplicated().sum() == 0
    assert cleaned.isna().sum().sum() == 0
    assert all(
        cleaned[col].astype(str).str.strip().eq(cleaned[col].astype(str)).all()
        for col in ["customer_id", "product_category", "city"]
    )


def test_memory_reduction_is_at_least_50_percent():
    raw = ingest_raw_dataset(DATA_PATH)
    cleaned = clean_and_impute_ecommerce(raw)
    optimized, reduction, _, _ = optimize_memory(cleaned)

    assert reduction >= 50.0
    assert str(optimized["customer_id"].dtype) == "category"
    assert str(optimized["product_category"].dtype) == "category"


def test_monthly_retention_uses_customer_month_activity():
    raw = ingest_raw_dataset(DATA_PATH)
    cleaned = clean_and_impute_ecommerce(raw)
    optimized, _, _, _ = optimize_memory(cleaned)
    retention = monthly_customer_retention(optimized)

    assert not retention.empty
    assert {
        "month",
        "active_customers",
        "retained_customers",
        "retention_rate_pct",
    }.issubset(retention.columns)
    assert retention["retention_rate_pct"].between(0, 100).all()


def test_melt_and_multi_level_pivot():
    raw = ingest_raw_dataset(DATA_PATH)
    cleaned = clean_and_impute_ecommerce(raw)
    optimized, _, _, _ = optimize_memory(cleaned)
    long_df, pivot = reshape_and_pivot(optimized)

    assert {"metric", "value"}.issubset(long_df.columns)
    assert isinstance(pivot.index, pd.MultiIndex)
    assert pivot.isna().sum().sum() == 0
