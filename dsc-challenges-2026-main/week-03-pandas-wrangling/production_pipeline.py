"""
production_pipeline.py — Production-scale Pandas wrangling pipeline.

Challenge coverage:
1. Ingest an uncurated e-commerce dataset with >= 200,000 raw rows.
2. Clean timestamps, strip whitespace, remove duplicates, and impute numeric
   values with group-wise medians.
3. Downcast numeric types and convert strings to category; report RAM reduction.
4. Calculate monthly customer retention with:
       groupby(["customer_id", pd.Grouper(freq="M")])
5. Reshape wide -> long with pd.melt().
6. Build a multi-level pivot table.
7. Export analytical outputs to Apache Parquet.

Run:
    python production_pipeline.py
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, Tuple

import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_INPUT = BASE_DIR / "data" / "ecommerce_raw_200k.csv"
OUTPUT_DIR = BASE_DIR / "outputs"


def ingest_raw_dataset(path: Path = DEFAULT_INPUT) -> pd.DataFrame:
    """Read the raw CSV and validate the minimum row-count requirement."""
    df = pd.read_csv(path, low_memory=False)
    if len(df) < 200_000:
        raise ValueError(
            f"Raw dataset must contain at least 200,000 rows; found {len(df):,}."
        )
    return df


def clean_and_impute_ecommerce(df: pd.DataFrame) -> pd.DataFrame:
    """Clean raw e-commerce records and fill numeric gaps by group median."""
    cleaned = df.copy()

    # Strip whitespace from all string-like columns.
    string_cols = cleaned.select_dtypes(include=["object", "string"]).columns
    for col in string_cols:
        cleaned[col] = cleaned[col].astype("string").str.strip()

    # Parse corrupted timestamps; invalid records cannot participate in
    # time-based retention metrics, so they are removed.
    cleaned["timestamp"] = pd.to_datetime(
        cleaned["timestamp"], errors="coerce", format="mixed"
    )
    cleaned = cleaned.dropna(subset=["timestamp"])

    # Remove exact duplicate records.
    cleaned = cleaned.drop_duplicates().reset_index(drop=True)

    # Impute numeric values using the median within product_category.
    numeric_cols = cleaned.select_dtypes(include=[np.number]).columns
    group = cleaned.groupby("product_category", observed=True)

    for col in numeric_cols:
        group_median = group[col].transform("median")
        cleaned[col] = cleaned[col].fillna(group_median)
        cleaned[col] = cleaned[col].fillna(cleaned[col].median())

    # Make any unexpected missing strings explicit.
    for col in string_cols:
        cleaned[col] = cleaned[col].fillna("UNKNOWN")

    return cleaned.reset_index(drop=True)


def optimize_memory(df: pd.DataFrame) -> Tuple[pd.DataFrame, float, float, float]:
    """Downcast numerics and convert strings to category.

    Returns:
        optimized_df, reduction_percent, before_mb, after_mb
    """
    optimized = df.copy()
    before_bytes = optimized.memory_usage(deep=True).sum()

    # Compact numeric representation.
    for col in optimized.select_dtypes(include=["float64"]).columns:
        optimized[col] = optimized[col].astype("float32")

    for col in optimized.select_dtypes(include=["int64"]).columns:
        optimized[col] = pd.to_numeric(optimized[col], downcast="integer")

    # Category encoding is especially effective for repeated string values.
    for col in optimized.select_dtypes(include=["object", "string"]).columns:
        optimized[col] = optimized[col].astype("category")

    after_bytes = optimized.memory_usage(deep=True).sum()
    reduction = (before_bytes - after_bytes) / before_bytes * 100
    return (
        optimized,
        float(reduction),
        before_bytes / (1024**2),
        after_bytes / (1024**2),
    )


def monthly_customer_retention(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate monthly active customers and previous-month retention."""
    indexed = df.set_index("timestamp")

    # Required grouping pattern from the sprint specification.
    monthly_customer = (
        indexed.groupby(
            ["customer_id", pd.Grouper(freq="M")],
            observed=True,
        )
        .size()
        .rename("orders")
        .reset_index()
    )

    monthly_customer["month"] = (
        monthly_customer["timestamp"].dt.to_period("M").dt.to_timestamp()
    )

    active_pairs = set(
        zip(monthly_customer["customer_id"], monthly_customer["month"])
    )

    monthly_customer["previous_month"] = (
        monthly_customer["month"] - pd.DateOffset(months=1)
    )
    monthly_customer["retained_from_previous_month"] = [
        (customer, previous_month) in active_pairs
        for customer, previous_month in zip(
            monthly_customer["customer_id"],
            monthly_customer["previous_month"],
        )
    ]

    retention = (
        monthly_customer.groupby("month", observed=True)
        .agg(
            active_customers=("customer_id", "nunique"),
            retained_customers=("retained_from_previous_month", "sum"),
        )
        .reset_index()
    )

    retention["retention_rate_pct"] = np.where(
        retention["active_customers"] > 0,
        retention["retained_customers"] / retention["active_customers"] * 100,
        0.0,
    ).round(2)

    return retention


def reshape_and_pivot(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Create a long-format metric table and a multi-level pivot table."""
    metric_cols = [
        "quantity",
        "unit_price",
        "discount",
        "gross_amount",
        "net_amount",
    ]

    long_df = pd.melt(
        df,
        id_vars=[
            "customer_id",
            "timestamp",
            "order_id",
            "product_category",
            "city",
            "payment_method",
            "order_status",
        ],
        value_vars=metric_cols,
        var_name="metric",
        value_name="value",
    )

    multi_level_pivot = pd.pivot_table(
        long_df,
        index=["city", "product_category"],
        columns="metric",
        values="value",
        aggfunc="mean",
        fill_value=0.0,
        observed=True,
    ).round(2)

    return long_df, multi_level_pivot


def export_parquet(
    cleaned: pd.DataFrame,
    retention: pd.DataFrame,
    long_df: pd.DataFrame,
    pivot: pd.DataFrame,
    output_dir: Path = OUTPUT_DIR,
) -> Dict[str, Path]:
    """Export all required analytical artifacts as Apache Parquet."""
    output_dir.mkdir(parents=True, exist_ok=True)

    paths = {
        "cleaned": output_dir / "ecommerce_cleaned_optimized.parquet",
        "retention": output_dir / "monthly_customer_retention.parquet",
        "long": output_dir / "ecommerce_metrics_long.parquet",
        "pivot": output_dir / "multi_level_sales_pivot.parquet",
    }

    try:
        cleaned.to_parquet(paths["cleaned"], index=False, engine="pyarrow")
        retention.to_parquet(paths["retention"], index=False, engine="pyarrow")
        long_df.to_parquet(paths["long"], index=False, engine="pyarrow")
        pivot.to_parquet(paths["pivot"], engine="pyarrow")
    except ImportError as exc:
        raise RuntimeError(
            "Apache Parquet export requires pyarrow. Install dependencies with "
            "'pip install -r requirements.txt' and run this script again."
        ) from exc

    return paths


def run_pipeline(
    input_path: Path = DEFAULT_INPUT,
    output_dir: Path = OUTPUT_DIR,
) -> Dict[str, object]:
    """Run the complete Week 3 production pipeline."""
    raw = ingest_raw_dataset(input_path)
    raw_memory_mb = raw.memory_usage(deep=True).sum() / (1024**2)

    cleaned = clean_and_impute_ecommerce(raw)
    optimized, reduction, cleaned_before_mb, after_mb = optimize_memory(cleaned)
    raw_to_optimized_reduction = (raw_memory_mb - after_mb) / raw_memory_mb * 100

    if reduction < 50:
        raise AssertionError(
            f"RAM reduction target not met: {reduction:.2f}% (< 50%)."
        )

    retention = monthly_customer_retention(optimized)
    long_df, pivot = reshape_and_pivot(optimized)
    parquet_paths = export_parquet(
        optimized, retention, long_df, pivot, output_dir
    )

    parsed_raw_timestamps = pd.to_datetime(
        raw["timestamp"], errors="coerce", format="mixed"
    )
    invalid_timestamp_rows = int(parsed_raw_timestamps.isna().sum())
    valid_raw = raw.loc[parsed_raw_timestamps.notna()]
    duplicate_rows_after_timestamp_cleaning = int(valid_raw.duplicated().sum())

    report = {
        "raw_rows": len(raw),
        "cleaned_rows": len(cleaned),
        "invalid_timestamp_rows_removed": invalid_timestamp_rows,
        "duplicate_rows_removed": duplicate_rows_after_timestamp_cleaning,
        "missing_values_after_cleaning": int(cleaned.isna().sum().sum()),
        "raw_memory_before_mb": round(raw_memory_mb, 2),
        "cleaned_memory_before_mb": round(cleaned_before_mb, 2),
        "optimized_memory_after_mb": round(after_mb, 2),
        "memory_reduction_percent_same_row_cleaned": round(reduction, 2),
        "memory_reduction_percent_raw_to_optimized": round(
            raw_to_optimized_reduction, 2
        ),
        "retention_months": len(retention),
        "long_rows": len(long_df),
        "pivot_shape": tuple(pivot.shape),
        "parquet_outputs": {k: str(v) for k, v in parquet_paths.items()},
    }

    pd.Series(report, dtype="object").to_json(
        output_dir / "pipeline_report.json", indent=2
    )
    return report


if __name__ == "__main__":
    result = run_pipeline()
    print("\n=== WEEK 3 PRODUCTION PIPELINE ===")
    for key, value in result.items():
        print(f"{key}: {value}")
