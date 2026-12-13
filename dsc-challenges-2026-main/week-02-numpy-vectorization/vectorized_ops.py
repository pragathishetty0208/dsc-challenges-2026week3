"""
vectorized_ops.py — High-Performance NumPy Mathematical Kernels
Data Science Club (DSC KLE) — Sprint Challenge Week 2

Instructions for Recruits:
1. Update STUDENT_USN with your KLE USN (e.g. "01FE25BCS085").
2. Implement the functions marked with # TODO:
   - euclidean_distance_vectorized(a, b)
   - pairwise_distance_matrix(X)
   - fit_ols(X, y)
3. Run the local self-grader:
   python verify_submission.py
   or
   pytest test_vectorized_ops.py -v
"""

import hashlib
import numpy as np

# ==============================================================================
# RECRUIT IDENTIFIER (Set your actual university USN before running tests)
# ==============================================================================
STUDENT_USN = "01FEXXXXXXXX"  # e.g., "01FE25BCS122" or "01FE26BCI049"


def get_student_seed(usn: str) -> int:
    """Generates a deterministic integer seed from a student USN."""
    h = hashlib.md5(usn.strip().upper().encode("utf-8")).hexdigest()
    return int(h[:8], 16) % 100000


def euclidean_distance_loop(a: np.ndarray, b: np.ndarray) -> float:
    """Computes Euclidean distance using pure Python loops (slow baseline)."""
    assert len(a) == len(b), "Arrays must be of identical length"
    total = 0.0
    for i in range(len(a)):
        diff = a[i] - b[i]
        total += diff * diff
    return float(total ** 0.5)


def euclidean_distance_vectorized(a: np.ndarray, b: np.ndarray) -> float:
    """
    Computes Euclidean distance using vectorized NumPy operations.
    Must be 20x-100x faster than euclidean_distance_loop without any Python loops.
    
    Args:
        a (np.ndarray): 1D array of shape (N,)
        b (np.ndarray): 1D array of shape (N,)
        
    Returns:
        float: Euclidean distance between vectors a and b
    """
    # TODO: Implement using np.linalg.norm or vector subtraction and np.sum
    raise NotImplementedError("Task 1: Implement euclidean_distance_vectorized")


def pairwise_distance_matrix(X: np.ndarray) -> np.ndarray:
    """
    Computes all pairwise Euclidean distances between N points in D dimensions.
    
    Args:
        X (np.ndarray): Shape (N, D) coordinate matrix
        
    Returns:
        np.ndarray: Pairwise distance matrix of shape (N, N).
                    Must NOT use any Python for-loops! Use broadcasting mechanics.
    """
    # TODO: Implement via broadcasting: (X[:, np.newaxis, :] - X[np.newaxis, :, :])
    raise NotImplementedError("Task 2: Implement pairwise_distance_matrix without loops")


def fit_ols(X: np.ndarray, y: np.ndarray) -> np.ndarray:
    """
    Computes Ordinary Least Squares weights theta = (X^T X)^{-1} X^T y.
    
    Args:
        X (np.ndarray): Shape (N, D) design matrix (features)
        y (np.ndarray): Shape (N,) or (N, 1) target vector
        
    Returns:
        np.ndarray: Parameter weights theta of shape (D,)
    """
    # TODO: Implement closed-form OLS using np.linalg.pinv and matrix multiplication (@)
    raise NotImplementedError("Task 3: Implement fit_ols closed-form weights")
