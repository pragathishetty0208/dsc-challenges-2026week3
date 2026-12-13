"""
sql_tasks.py — Enterprise SQL Pipelines & Odd Sem Final Showcase
Data Science Club (DSC KLE) — Sprint Challenge Week 6

Instructions for Recruits:
1. Update STUDENT_USN with your KLE USN.
2. Complete the functions marked with # TODO:
   - query_top_spending_customers(db_path, limit)
   - query_monthly_running_revenue(db_path)
   - query_customer_order_ranks(db_path)
3. Verify your solution locally:
   python verify_submission.py
   or
   pytest test_sql_pipeline.py -v
"""

import sqlite3
from typing import Optional
import pandas as pd

# ==============================================================================
# RECRUIT IDENTIFIER
# ==============================================================================
STUDENT_USN = "01FEXXXXXXXX"  # e.g., "01FE25BCS085"


def query_top_spending_customers(db_path: str, limit: int = 5) -> pd.DataFrame:
    """
    Query top spending customers across completed orders.
    
    SQL Requirements:
    - Join 'customers' (c) and 'orders' (o) on customer_id
    - Filter for o.status = 'COMPLETED'
    - Aggregate:
        * SUM(o.amount) rounded to 2 decimals as 'total_spend'
        * COUNT(o.order_id) as 'order_count'
    - Group by c.customer_id, c.name
    - Order by total_spend descending
    - Limit to top N customers (parameter limit)
    
    Columns in output: ['customer_id', 'name', 'total_spend', 'order_count']
    
    Args:
        db_path (str): Path to SQLite database file
        limit (int): Number of top records to return (default 5)
        
    Returns:
        pd.DataFrame: Result DataFrame
    """
    # TODO: Write SQL JOIN & GROUP BY query using sqlite3 and pd.read_sql_query
    raise NotImplementedError("Task 1: Implement query_top_spending_customers")


def query_monthly_running_revenue(db_path: str) -> pd.DataFrame:
    """
    Calculate monthly revenue and running cumulative revenue using Common Table Expressions (CTE)
    and Window Functions.
    
    SQL Requirements:
    1. Extract month in 'YYYY-MM' format: SUBSTR(order_date, 1, 7) AS month
    2. Sum completed order amounts per month as 'monthly_revenue'
    3. Use window function:
       SUM(monthly_revenue) OVER (ORDER BY month ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)
       as 'running_revenue'
    4. Order chronologically by month ascending
    
    Columns in output: ['month', 'monthly_revenue', 'running_revenue']
    
    Args:
        db_path (str): Path to SQLite database file
        
    Returns:
        pd.DataFrame: Monthly and cumulative running revenue
    """
    # TODO: Implement CTE + SUM() OVER window function
    raise NotImplementedError("Task 2: Implement query_monthly_running_revenue")


def query_customer_order_ranks(db_path: str) -> pd.DataFrame:
    """
    Rank each customer's completed orders from most recent to oldest using ROW_NUMBER() window function.
    
    SQL Requirements:
    - Select:
        * customer_id
        * order_id
        * order_date
        * amount
        * ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS order_rank
    - Filter for status = 'COMPLETED'
    - Order by customer_id ASC, order_rank ASC
    
    Columns in output: ['customer_id', 'order_id', 'order_date', 'amount', 'order_rank']
    
    Args:
        db_path (str): Path to SQLite database file
        
    Returns:
        pd.DataFrame: Ranked orders per customer
    """
    # TODO: Implement ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)
    raise NotImplementedError("Task 3: Implement query_customer_order_ranks")
