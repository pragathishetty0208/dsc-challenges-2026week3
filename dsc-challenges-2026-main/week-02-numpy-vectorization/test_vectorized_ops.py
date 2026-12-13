"""
test_vectorized_ops.py — Automated Unit Tests & Speed Benchmarks
Data Science Club (DSC KLE) — Sprint Challenge Week 2
"""

import sys
import os
import time
from pathlib import Path
import numpy as np
import pytest

# Ensure parent directory is in sys.path for local module resolution
current_dir = Path(__file__).parent.resolve()
if str(current_dir) not in sys.path:
    sys.path.insert(0, str(current_dir))

from vectorized_ops import (
    STUDENT_USN,
    get_student_seed,
    euclidean_distance_loop,
    euclidean_distance_vectorized,
    pairwise_distance_matrix,
    fit_ols
)


def test_student_usn_configured():
    """Verify that student replaced placeholder USN with their university USN."""
    assert "XXXX" not in STUDENT_USN, (
        "Please update STUDENT_USN in vectorized_ops.py with your real university USN!"
    )
    assert len(STUDENT_USN.strip()) >= 8, (
        f"STUDENT_USN '{STUDENT_USN}' is too short. Please use your standard KLE USN (e.g. '01FE25BCS085')."
    )


def test_euclidean_distance_correctness():
    """Verify vectorized distance matches mathematical ground truth using USN seed."""
    seed = get_student_seed(STUDENT_USN)
    rng = np.random.default_rng(seed)
    
    a = rng.standard_normal(1000)
    b = rng.standard_normal(1000)
    
    dist_loop = euclidean_distance_loop(a, b)
    dist_vec = euclidean_distance_vectorized(a, b)
    
    assert np.isclose(dist_loop, dist_vec, rtol=1e-5), (
        f"Vectorized distance ({dist_vec:.6f}) does not match loop ground truth ({dist_loop:.6f})!"
    )


def test_vectorization_speedup():
    """Verify vectorized implementation achieves at least 15x-20x speedup over Python loop."""
    rng = np.random.default_rng(42)
    N = 500_000
    a = rng.standard_normal(N)
    b = rng.standard_normal(N)
    
    # Time loop baseline on smaller slice and extrapolate
    t0 = time.perf_counter()
    _ = euclidean_distance_loop(a[:50_000], b[:50_000])
    loop_time = (time.perf_counter() - t0) * 10
    
    # Time vectorized implementation on full array
    t0 = time.perf_counter()
    _ = euclidean_distance_vectorized(a, b)
    vec_time = time.perf_counter() - t0
    
    speedup = loop_time / max(vec_time, 1e-6)
    print(f"\n[BENCHMARK] Loop: {loop_time*1000:.2f}ms | Vectorized: {vec_time*1000:.2f}ms | Speedup: {speedup:.1f}x")
    assert speedup >= 15.0, (
        f"Vectorized operation was only {speedup:.1f}x faster. Ensure you are utilizing native NumPy operations without Python loops!"
    )


def test_pairwise_distance_matrix_shape_and_values():
    """Verify pairwise distance matrix computed via broadcasting without loops."""
    X = np.array([
        [0.0, 0.0],
        [3.0, 0.0],
        [0.0, 4.0]
    ])
    
    dist_matrix = pairwise_distance_matrix(X)
    assert isinstance(dist_matrix, np.ndarray), "Output must be a numpy ndarray"
    assert dist_matrix.shape == (3, 3), f"Expected shape (3, 3), got {dist_matrix.shape}"
    
    # Known 3-4-5 right triangle distances
    assert np.isclose(dist_matrix[0, 1], 3.0), "Distance between (0,0) and (3,0) should be 3.0"
    assert np.isclose(dist_matrix[0, 2], 4.0), "Distance between (0,0) and (0,4) should be 4.0"
    assert np.isclose(dist_matrix[1, 2], 5.0), "Distance between (3,0) and (0,4) should be 5.0"
    assert np.allclose(np.diag(dist_matrix), 0.0), "Diagonal distances must be 0.0!"


def test_fit_ols():
    """Verify closed-form OLS parameter estimates match ground truth weights."""
    rng = np.random.default_rng(123)
    N, D = 100, 3
    X = rng.standard_normal((N, D))
    true_theta = np.array([2.5, -1.2, 0.8])
    y = X @ true_theta + rng.normal(0, 0.01, size=N)
    
    estimated_theta = fit_ols(X, y)
    assert isinstance(estimated_theta, np.ndarray), "Output must be a numpy ndarray"
    assert estimated_theta.shape == (D,), f"Expected weights shape ({D},), got {estimated_theta.shape}"
    assert np.allclose(estimated_theta, true_theta, atol=0.05), (
        f"OLS weights deviation exceeds tolerance! Expected ~{true_theta}, got {estimated_theta}"
    )
