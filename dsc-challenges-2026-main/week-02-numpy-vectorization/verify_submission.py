#!/usr/bin/env python3
"""
verify_submission.py â€” Automated Sprint Self-Grader for Week 2
Data Science Club (DSC KLE) â€” KLE Technological University

Run this script locally inside your week-02-numpy-vectorization/ folder:
    python verify_submission.py
"""

import sys
import os
import subprocess
import time
from pathlib import Path

# Ensure UTF-8 output handling across Windows consoles
if hasattr(sys.stdout, 'reconfigure'):
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

# ANSI colors for terminal feedback
C_RESET = "\033[0m"
C_BOLD = "\033[1m"
C_GREEN = "\033[32m"
C_RED = "\033[31m"
C_YELLOW = "\033[33m"
C_CYAN = "\033[36m"
C_BLUE = "\033[34m"

def print_banner():
    print(f"\n{C_BOLD}{C_CYAN}+--------------------------------------------------------------+{C_RESET}")
    print(f"{C_BOLD}{C_CYAN}|     DSC KLE 2026 -- WEEK 2 SPRINT AUTO-VERIFICATION SUITE    |{C_RESET}")
    print(f"{C_BOLD}{C_CYAN}+--------------------------------------------------------------+{C_RESET}")
    print(f"{C_BLUE}Auditorium 2 * KLE Tech * Lead: Sarosh Kumar * Faculty: Prof. Sneha{C_RESET}\n")

def find_git_root(start_dir):
    curr = Path(start_dir).resolve()
    while curr != curr.parent:
        if (curr / ".git").exists():
            return curr
        curr = curr.parent
    return None

def main():
    print_banner()

    curr_dir = Path(__file__).parent.resolve()
    if str(curr_dir) not in sys.path:
        sys.path.insert(0, str(curr_dir))

    git_root = find_git_root(curr_dir)
    passed_checks = 0
    total_checks = 7

    # =========================================================================
    # CHECK 1: Local Git Repository Initialized
    # =========================================================================
    print(f"{C_BOLD}[Check 1/7] Local Git Monorepo Initialized{C_RESET}")
    if git_root:
        passed_checks += 1
        print(f"  {C_GREEN}[PASS]{C_RESET} Found active Git root at: {git_root}\n")
    else:
        print(f"  {C_RED}[FAIL]{C_RESET} No .git repository found in current or parent directories.")
        print(f"    {C_YELLOW}Hint:{C_RESET} Ensure you are inside your cloned dsc-challenges-2026 repository.\n")

    # =========================================================================
    # CHECK 2: NumPy Installation & Version Check
    # =========================================================================
    print(f"{C_BOLD}[Check 2/7] NumPy Environment Check{C_RESET}")
    try:
        import numpy as np
        passed_checks += 1
        print(f"  {C_GREEN}[PASS]{C_RESET} NumPy installed successfully (v{np.__version__})\n")
    except ImportError:
        print(f"  {C_RED}[FAIL]{C_RESET} NumPy is not installed in your current Python environment.")
        print(f"    {C_YELLOW}Fix by running:{C_RESET} pip install -r ../requirements.txt\n")
        sys.exit(1)

    # =========================================================================
    # CHECK 3: Student USN Configuration
    # =========================================================================
    print(f"{C_BOLD}[Check 3/7] University USN Configuration{C_RESET}")
    try:
        import vectorized_ops
        usn = getattr(vectorized_ops, "STUDENT_USN", "").strip().upper()
        if "XXXX" in usn or not usn:
            print(f"  {C_RED}[FAIL]{C_RESET} STUDENT_USN is still set to placeholder '{usn}'.")
            print(f"    {C_YELLOW}Fix:{C_RESET} Open vectorized_ops.py and set STUDENT_USN = '01FE...'\n")
        else:
            passed_checks += 1
            print(f"  {C_GREEN}[PASS]{C_RESET} Registered USN: {usn}\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Could not import vectorized_ops: {e}\n")

    # =========================================================================
    # CHECK 4: Task 1 - Vectorized Euclidean Distance Correctness
    # =========================================================================
    print(f"{C_BOLD}[Check 4/7] Task 1: Vectorized Euclidean Distance Correctness{C_RESET}")
    try:
        seed = vectorized_ops.get_student_seed(usn) if 'usn' in locals() and usn else 42
        rng = np.random.default_rng(seed)
        a = rng.standard_normal(1000)
        b = rng.standard_normal(1000)
        
        loop_val = vectorized_ops.euclidean_distance_loop(a, b)
        vec_val = vectorized_ops.euclidean_distance_vectorized(a, b)
        
        if np.isclose(loop_val, vec_val, rtol=1e-5):
            passed_checks += 1
            print(f"  {C_GREEN}[PASS]{C_RESET} Vectorized output ({vec_val:.4f}) matches ground truth ({loop_val:.4f})\n")
        else:
            print(f"  {C_RED}[FAIL]{C_RESET} Vectorized output ({vec_val:.4f}) differs from loop result ({loop_val:.4f})\n")
    except NotImplementedError:
        print(f"  {C_YELLOW}[TODO]{C_RESET} euclidean_distance_vectorized() is not yet implemented.\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Error evaluating euclidean_distance_vectorized(): {e}\n")

    # =========================================================================
    # CHECK 5: Task 1 - Vectorization Speedup Benchmark (>=15x)
    # =========================================================================
    print(f"{C_BOLD}[Check 5/7] Task 1: Execution Speedup Benchmark (>=15x faster){C_RESET}")
    try:
        rng = np.random.default_rng(42)
        N = 500_000
        a = rng.standard_normal(N)
        b = rng.standard_normal(N)
        
        t0 = time.perf_counter()
        _ = vectorized_ops.euclidean_distance_loop(a[:50_000], b[:50_000])
        loop_time = (time.perf_counter() - t0) * 10
        
        t0 = time.perf_counter()
        _ = vectorized_ops.euclidean_distance_vectorized(a, b)
        vec_time = time.perf_counter() - t0
        
        speedup = loop_time / max(vec_time, 1e-6)
        if speedup >= 15.0:
            passed_checks += 1
            print(f"  {C_GREEN}[PASS]{C_RESET} Benchmark speedup: {speedup:.1f}x (Loop: {loop_time*1000:.1f}ms vs Vectorized: {vec_time*1000:.1f}ms)\n")
        else:
            print(f"  {C_RED}[FAIL]{C_RESET} Speedup was only {speedup:.1f}x (Required: >=15.0x). Ensure you avoided Python loops.\n")
    except NotImplementedError:
        print(f"  {C_YELLOW}[TODO]{C_RESET} Waiting for euclidean_distance_vectorized implementation.\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Speedup benchmark failed: {e}\n")

    # =========================================================================
    # CHECK 6: Task 2 - Pairwise Distance Matrix via Broadcasting
    # =========================================================================
    print(f"{C_BOLD}[Check 6/7] Task 2: Pairwise Distance Matrix via Broadcasting{C_RESET}")
    try:
        X = np.array([[0.0, 0.0], [3.0, 0.0], [0.0, 4.0]])
        dist_mat = vectorized_ops.pairwise_distance_matrix(X)
        
        if (
            isinstance(dist_mat, np.ndarray) and
            dist_mat.shape == (3, 3) and
            np.isclose(dist_mat[0, 1], 3.0) and
            np.isclose(dist_mat[0, 2], 4.0) and
            np.isclose(dist_mat[1, 2], 5.0) and
            np.allclose(np.diag(dist_mat), 0.0)
        ):
            passed_checks += 1
            print(f"  {C_GREEN}[PASS]{C_RESET} Pairwise distance matrix shape (3,3) and right-triangle metrics verified!\n")
        else:
            print(f"  {C_RED}[FAIL]{C_RESET} Matrix values or shape incorrect. Got:\n{dist_mat}\n")
    except NotImplementedError:
        print(f"  {C_YELLOW}[TODO]{C_RESET} pairwise_distance_matrix() is not yet implemented.\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Error evaluating pairwise_distance_matrix(): {e}\n")

    # =========================================================================
    # CHECK 7: Task 3 - Ordinary Least Squares (OLS) Closed-Form Weights
    # =========================================================================
    print(f"{C_BOLD}[Check 7/7] Task 3: Ordinary Least Squares (OLS) Closed-Form{C_RESET}")
    try:
        rng = np.random.default_rng(123)
        N, D = 100, 3
        X_reg = rng.standard_normal((N, D))
        true_theta = np.array([2.5, -1.2, 0.8])
        y_reg = X_reg @ true_theta + rng.normal(0, 0.01, size=N)
        
        estimated = vectorized_ops.fit_ols(X_reg, y_reg)
        if isinstance(estimated, np.ndarray) and estimated.shape == (D,) and np.allclose(estimated, true_theta, atol=0.05):
            passed_checks += 1
            print(f"  {C_GREEN}[PASS]{C_RESET} OLS weights estimated accurately within tolerance: {estimated.round(3)}\n")
        else:
            print(f"  {C_RED}[FAIL]{C_RESET} OLS weights deviation exceeds tolerance. Expected {true_theta}, got {estimated}\n")
    except NotImplementedError:
        print(f"  {C_YELLOW}[TODO]{C_RESET} fit_ols() is not yet implemented.\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Error evaluating fit_ols(): {e}\n")

    # =========================================================================
    # FINAL SUMMARY REPORT
    # =========================================================================
    print(f"{C_BOLD}{C_CYAN}----------------------------------------------------------------{C_RESET}")
    print(f"{C_BOLD}SUMMARY: {passed_checks} of {total_checks} checks passed.{C_RESET}")
    print(f"{C_BOLD}{C_CYAN}----------------------------------------------------------------{C_RESET}")

    if passed_checks == total_checks:
        print(f"\n{C_BOLD}{C_GREEN}ðŸŒŸ ALL CHECKS PASSED PERFECTLY! ðŸŒŸ{C_RESET}")
        print("Your Week 2 sprint challenge is ready for submission.")
        print(f"\n{C_BOLD}Final steps to submit:{C_RESET}")
        print("  1. git add .")
        print('  2. git commit -m "feat(week02): complete high-performance numpy kernels"')
        print("  3. git push origin main")
        print("  4. Submit your GitHub fork URL on DSC Nexus:")
        print("     https://dsc-nexus.onrender.com (/modules -> Week 2)\n")
    else:
        print(f"\n{C_YELLOW}[!] {total_checks - passed_checks} check(s) remaining.{C_RESET}")
        print("Complete the TODOs in vectorized_ops.py and run 'python verify_submission.py' again.\n")

if __name__ == "__main__":
    main()
