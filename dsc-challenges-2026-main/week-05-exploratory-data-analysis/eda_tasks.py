"""
eda_tasks.py — Analytical Storytelling & Advanced Exploratory Data Analysis
Data Science Club (DSC KLE) — Sprint Challenge Week 5

Instructions for Recruits:
1. Update STUDENT_USN with your KLE USN.
2. Complete the functions marked with # TODO:
   - compute_distribution_stats(df, column)
   - detect_and_cap_outliers_iqr(df, column, factor)
   - calculate_correlation_matrix(df, columns)
3. Verify your solution locally:
   python verify_submission.py
   or
   pytest test_eda.py -v
"""

from typing import Tuple, Dict, Any, List
import pandas as pd
import numpy as np

# ==============================================================================
# RECRUIT IDENTIFIER
# ==============================================================================
STUDENT_USN = "01FEXXXXXXXX"  # e.g., "01FE25BCS085"


def compute_distribution_stats(df: pd.DataFrame, column: str) -> Dict[str, float]:
    """
    Calculate essential statistical distribution metrics for a given numerical column.
    
    Metrics required (all rounded to 2 decimal places):
    - "mean": Arithmetic average
    - "median": 50th percentile
    - "std": Sample standard deviation (ddof=1)
    - "skewness": Fisher-Pearson skewness coefficient (pandas .skew())
    - "iqr": Interquartile range (75th percentile - 25th percentile)
    
    Args:
        df (pd.DataFrame): Input clinical dataset
        column (str): Numerical column name
        
    Returns:
        Dict[str, float]: Dictionary with keys 'mean', 'median', 'std', 'skewness', 'iqr'
    """
    # TODO: Calculate distribution statistics and round each to 2 decimal places
    raise NotImplementedError("Task 1: Implement compute_distribution_stats")


def detect_and_cap_outliers_iqr(
    df: pd.DataFrame, 
    column: str, 
    factor: float = 1.5
) -> Tuple[pd.DataFrame, int]:
    """
    Identify and cap extreme numerical outliers using Tukey's Interquartile Range (IQR) method.
    
    Algorithm:
    1. Calculate Q1 (25th percentile) and Q3 (75th percentile).
    2. Compute IQR = Q3 - Q1.
    3. Define lower fence = Q1 - (factor * IQR) and upper fence = Q3 + (factor * IQR).
    4. Count the number of records strictly outside [lower fence, upper fence].
    5. Cap / winsorize the column values to lie within [lower fence, upper fence] in a copy of df.
    
    Args:
        df (pd.DataFrame): Input dataset
        column (str): Column name to inspect and cap
        factor (float): IQR threshold multiplier (default 1.5)
        
    Returns:
        Tuple[pd.DataFrame, int]: (DataFrame with capped column, count of capped outliers)
    """
    # TODO: Implement IQR calculation, fence clipping, and outlier counting
    raise NotImplementedError("Task 2: Implement detect_and_cap_outliers_iqr")


def calculate_correlation_matrix(df: pd.DataFrame, columns: List[str]) -> pd.DataFrame:
    """
    Compute the pairwise Pearson correlation matrix across selected numerical columns.
    
    Requirements:
    - Compute standard Pearson correlation coefficient
    - Round all coefficients to 3 decimal places
    - Output must be an NxN DataFrame indexed and columned by the specified columns
    
    Args:
        df (pd.DataFrame): Input dataset
        columns (List[str]): List of column names to correlate
        
    Returns:
        pd.DataFrame: Symmetrical correlation matrix
    """
    # TODO: Compute correlation matrix on selected columns rounded to 3 decimals
    raise NotImplementedError("Task 3: Implement calculate_correlation_matrix")
