"""
wrangling_tasks.py — Week 3 Pandas Wrangling
Data Science Club (DSC KLE) — KLE Technological University
"""

from typing import Tuple
import pandas as pd
import numpy as np

# Replace with your real KLE USN before submission.
STUDENT_USN = "01FE26BEC299"


def optimize_memory(df: pd.DataFrame) -> Tuple[pd.DataFrame, float]:
    """Downcast numeric columns and convert string columns to category.

    Returns:
        (optimized_dataframe, percentage_memory_reduction)
    """
    optimized = df.copy()
    before = optimized.memory_usage(deep=True).sum()

    for col in optimized.select_dtypes(include=["float64"]).columns:
        optimized[col] = optimized[col].astype("float32")

    for col in optimized.select_dtypes(include=["int64"]).columns:
        optimized[col] = pd.to_numeric(optimized[col], downcast="integer")

    for col in optimized.select_dtypes(include=["object", "string"]).columns:
        optimized[col] = optimized[col].astype("category")

    after = optimized.memory_usage(deep=True).sum()
    reduction = ((before - after) / before) * 100 if before else 0.0
    return optimized, float(reduction)


def clean_and_impute(df: pd.DataFrame) -> pd.DataFrame:
    """Clean telemetry data and perform device-wise median/forward imputation."""
    cleaned = df.copy()

    cleaned["timestamp"] = pd.to_datetime(
        cleaned["timestamp"], format="mixed", errors="coerce"
    )

    cleaned["status"] = cleaned["status"].astype("string").str.strip().str.upper()
    cleaned["operating_mode"] = (
        cleaned["operating_mode"].astype("string").str.strip().str.upper()
    )
    cleaned["device_id"] = cleaned["device_id"].astype("string").str.strip()

    cleaned = cleaned.drop_duplicates().reset_index(drop=True)

    # Temperature: forward-fill within device, then use overall median
    cleaned = cleaned.sort_values(["device_id", "timestamp"]).reset_index(drop=True)
    cleaned["temperature"] = cleaned.groupby("device_id")["temperature"].ffill()
    cleaned["temperature"] = cleaned["temperature"].fillna(cleaned["temperature"].median())

    # Voltage: device-wise median, then global median as a final fallback
    device_voltage_median = cleaned.groupby("device_id")["voltage"].transform("median")
    cleaned["voltage"] = cleaned["voltage"].fillna(device_voltage_median)
    cleaned["voltage"] = cleaned["voltage"].fillna(cleaned["voltage"].median())

    # The supplied telemetry data has no missing categorical/error-code values.
    # Keep the function safe for future raw files as well.
    for col in ["device_id", "status", "operating_mode"]:
        cleaned[col] = cleaned[col].fillna("UNKNOWN")
    cleaned["error_code"] = cleaned["error_code"].fillna(0)

    return cleaned.reset_index(drop=True)


def build_device_pivot(df: pd.DataFrame) -> pd.DataFrame:
    """Build the required operating-mode × status temperature pivot."""
    pivot = pd.pivot_table(
        df,
        index="operating_mode",
        columns="status",
        values="temperature",
        aggfunc="mean",
        fill_value=0.0,
        observed=True,
    )
    return pivot.round(2)
