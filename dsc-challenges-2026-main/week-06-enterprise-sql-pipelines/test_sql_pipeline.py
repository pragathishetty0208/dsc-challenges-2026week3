"""
test_sql_pipeline.py — Automated Unit Tests for Week 6 Sprint
Data Science Club (DSC KLE) — KLE Technological University

Run locally:
    pytest test_sql_pipeline.py -v
"""

from pathlib import Path
import pytest
import pandas as pd
import sqlite3

import sql_tasks

DB_PATH = str(Path(__file__).parent / "data" / "enterprise_mock.db")


def test_usn_configured():
    """Verify recruit has configured their university USN."""
    usn = getattr(sql_tasks, "STUDENT_USN", "").strip().upper()
    assert usn, "STUDENT_USN must not be empty"
    assert "XXXX" not in usn, "Replace placeholder '01FEXXXXXXXX' with your real USN"
    assert usn.startswith("01FE"), f"USN should start with '01FE' (got {usn})"


def test_query_top_spending_customers():
    """Verify customer aggregation, order filtering, and descending sort."""
    df = sql_tasks.query_top_spending_customers(DB_PATH, limit=5)

    assert isinstance(df, pd.DataFrame), "query_top_spending_customers must return a DataFrame"
    assert len(df) == 5, f"Expected 5 records, got {len(df)}"
    
    expected_cols = ["customer_id", "name", "total_spend", "order_count"]
    assert list(df.columns) == expected_cols, f"Column mismatch. Expected {expected_cols}, got {list(df.columns)}"

    # Top customer verification
    top_cust = df.iloc[0]
    assert top_cust["customer_id"] == "CUST-103", f"Top customer expected CUST-103, got {top_cust['customer_id']}"
    assert abs(top_cust["total_spend"] - 9500.0) < 1e-2, f"Expected total_spend 9500.0, got {top_cust['total_spend']}"
    assert top_cust["order_count"] == 2, f"Expected 2 completed orders, got {top_cust['order_count']}"

    # Verify descending order
    assert (df["total_spend"].diff().dropna() <= 0).all(), "Results must be ordered by total_spend descending"


def test_query_monthly_running_revenue():
    """Verify CTE monthly grouping and cumulative window function."""
    df = sql_tasks.query_monthly_running_revenue(DB_PATH)

    assert isinstance(df, pd.DataFrame), "query_monthly_running_revenue must return a DataFrame"
    assert len(df) == 4, f"Expected 4 active months, got {len(df)}"
    
    expected_cols = ["month", "monthly_revenue", "running_revenue"]
    assert list(df.columns) == expected_cols, f"Columns mismatch. Expected {expected_cols}, got {list(df.columns)}"

    # Check cumulative running total logic
    assert abs(df.iloc[0]["running_revenue"] - 3350.0) < 1e-2, "First month running revenue should be 3350.0"
    assert abs(df.iloc[-1]["running_revenue"] - 33550.0) < 1e-2, "Final running revenue should sum to 33550.0"
    assert (df["running_revenue"].diff().dropna() > 0).all(), "Running revenue must strictly increase"


def test_query_customer_order_ranks():
    """Verify ROW_NUMBER() window partitioning and ordering."""
    df = sql_tasks.query_customer_order_ranks(DB_PATH)

    assert isinstance(df, pd.DataFrame), "query_customer_order_ranks must return a DataFrame"
    expected_cols = ["customer_id", "order_id", "order_date", "amount", "order_rank"]
    assert list(df.columns) == expected_cols, f"Columns mismatch: {list(df.columns)}"

    # Verify rank 1 is always the latest order for each customer
    cust101 = df[df["customer_id"] == "CUST-101"]
    assert len(cust101) == 3, f"CUST-101 should have 3 completed orders, found {len(cust101)}"
    
    rank1 = cust101[cust101["order_rank"] == 1].iloc[0]
    assert rank1["order_id"] == "ORD-5014", f"Latest order for CUST-101 should be ORD-5014, got {rank1['order_id']}"
    assert rank1["order_date"] == "2026-04-22"
