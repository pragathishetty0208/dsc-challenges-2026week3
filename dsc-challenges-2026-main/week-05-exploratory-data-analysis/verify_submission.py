#!/usr/bin/env python3
"""
verify_submission.py â€” Automated Sprint Self-Grader for Week 5
Data Science Club (DSC KLE) â€” KLE Technological University

Run this script locally inside your week-05-exploratory-data-analysis/ folder:
    python verify_submission.py
"""

import sys
import os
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
    print(f"{C_BOLD}{C_CYAN}|     DSC KLE 2026 -- WEEK 5 SPRINT AUTO-VERIFICATION SUITE    |{C_RESET}")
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
    # CHECK 2: Environment Check (Pandas, NumPy, Matplotlib, Seaborn)
    # =========================================================================
    print(f"{C_BOLD}[Check 2/7] Data Science & Visualization Stack Check{C_RESET}")
    try:
        import pandas as pd
        import numpy as np
        import matplotlib
        import seaborn
        passed_checks += 1
        print(f"  {C_GREEN}[PASS]{C_RESET} Stack ready: Pandas, NumPy, Matplotlib ({matplotlib.__version__}), Seaborn ({seaborn.__version__})\n")
    except ImportError as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Missing libraries: {e}")
        print(f"    {C_YELLOW}Fix by running:{C_RESET} pip install -r ../requirements.txt\n")
        sys.exit(1)

    # Load dataset
    data_path = curr_dir / "data" / "healthcare_telemetry.csv"
    if not data_path.exists():
        print(f"  {C_RED}[FAIL]{C_RESET} Missing dataset at {data_path}\n")
        sys.exit(1)
    df = pd.read_csv(data_path)

    # =========================================================================
    # CHECK 3: Student USN Configuration
    # =========================================================================
    print(f"{C_BOLD}[Check 3/7] University USN Configuration{C_RESET}")
    try:
        import eda_tasks
        usn = getattr(eda_tasks, "STUDENT_USN", "").strip().upper()
        if "XXXX" in usn or not usn:
            print(f"  {C_RED}[FAIL]{C_RESET} STUDENT_USN is still set to placeholder '{usn}'.")
            print(f"    {C_YELLOW}Fix:{C_RESET} Open eda_tasks.py and set STUDENT_USN = '01FE...'\n")
        else:
            passed_checks += 1
            print(f"  {C_GREEN}[PASS]{C_RESET} Registered USN: {usn}\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Could not import eda_tasks: {e}\n")

    # =========================================================================
    # CHECK 4: Task 1 - Distribution Statistics & Skewness
    # =========================================================================
    print(f"{C_BOLD}[Check 4/7] Task 1: Distribution Statistics & Skewness{C_RESET}")
    try:
        stats = eda_tasks.compute_distribution_stats(df, "heart_rate")
        if isinstance(stats, dict) and {"mean", "median", "std", "skewness", "iqr"}.issubset(stats.keys()):
            if abs(stats["mean"] - 74.15) <= 0.2 and abs(stats["skewness"] - 3.46) <= 0.2:
                passed_checks += 1
                print(f"  {C_GREEN}[PASS]{C_RESET} Verified stats: Mean={stats['mean']}, Median={stats['median']}, Skew={stats['skewness']}, IQR={stats['iqr']}\n")
            else:
                print(f"  {C_RED}[FAIL]{C_RESET} Metrics outside expected statistical bounds: {stats}\n")
        else:
            print(f"  {C_RED}[FAIL]{C_RESET} Returned object missing required keys: {stats}\n")
    except NotImplementedError:
        print(f"  {C_YELLOW}[TODO]{C_RESET} compute_distribution_stats() is not yet implemented.\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Error in compute_distribution_stats(): {e}\n")

    # =========================================================================
    # CHECK 5: Task 2 - Tukey IQR Outlier Detection
    # =========================================================================
    print(f"{C_BOLD}[Check 5/7] Task 2: Tukey IQR Outlier Detection{C_RESET}")
    capped_df = None
    try:
        capped_df, outliers_count = eda_tasks.detect_and_cap_outliers_iqr(df, "heart_rate", factor=1.5)
        if isinstance(outliers_count, int) and outliers_count == 5:
            passed_checks += 1
            print(f"  {C_GREEN}[PASS]{C_RESET} Successfully detected 5 extreme biometric anomalies using IQR fences!\n")
        else:
            print(f"  {C_RED}[FAIL]{C_RESET} Expected 5 outliers, detected: {outliers_count}\n")
    except NotImplementedError:
        print(f"  {C_YELLOW}[TODO]{C_RESET} detect_and_cap_outliers_iqr() is not yet implemented.\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Error in detect_and_cap_outliers_iqr(): {e}\n")

    # =========================================================================
    # CHECK 6: Task 2 - Outlier Capping / Winsorization
    # =========================================================================
    print(f"{C_BOLD}[Check 6/7] Task 2: Outlier Capping (Winsorization Bounds){C_RESET}")
    try:
        if capped_df is not None and isinstance(capped_df, pd.DataFrame):
            q1 = df["heart_rate"].quantile(0.25)
            q3 = df["heart_rate"].quantile(0.75)
            iqr = q3 - q1
            lower_fence = q1 - 1.5 * iqr
            upper_fence = q3 + 1.5 * iqr

            if capped_df["heart_rate"].min() >= lower_fence - 1e-4 and capped_df["heart_rate"].max() <= upper_fence + 1e-4:
                passed_checks += 1
                print(f"  {C_GREEN}[PASS]{C_RESET} Column values successfully bounded within [{lower_fence:.2f}, {upper_fence:.2f}]!\n")
            else:
                print(f"  {C_RED}[FAIL]{C_RESET} Values remain outside IQR fences after capping.\n")
        else:
            print(f"  {C_YELLOW}[SKIP]{C_RESET} Waiting for detect_and_cap_outliers_iqr() implementation.\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Error checking capping bounds: {e}\n")

    # =========================================================================
    # CHECK 7: Task 3 - Pearson Correlation Matrix
    # =========================================================================
    print(f"{C_BOLD}[Check 7/7] Task 3: Multi-attribute Pearson Correlation Matrix{C_RESET}")
    try:
        cols = ["age", "heart_rate", "systolic_bp", "glucose_level", "outcome_risk"]
        corr = eda_tasks.calculate_correlation_matrix(df, cols)
        if (
            isinstance(corr, pd.DataFrame) and
            corr.shape == (5, 5) and
            abs(corr.loc["age", "systolic_bp"] - corr.loc["systolic_bp", "age"]) < 1e-3 and
            corr.loc["age", "systolic_bp"] > 0.35
        ):
            passed_checks += 1
            print(f"  {C_GREEN}[PASS]{C_RESET} 5x5 symmetric correlation matrix verified with positive clinical trends!\n")
        else:
            print(f"  {C_RED}[FAIL]{C_RESET} Correlation matrix dimensions, symmetry, or values incorrect.\n")
    except NotImplementedError:
        print(f"  {C_YELLOW}[TODO]{C_RESET} calculate_correlation_matrix() is not yet implemented.\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Error in calculate_correlation_matrix(): {e}\n")

    # =========================================================================
    # FINAL SUMMARY REPORT
    # =========================================================================
    print(f"{C_BOLD}{C_CYAN}----------------------------------------------------------------{C_RESET}")
    print(f"{C_BOLD}SUMMARY: {passed_checks} of {total_checks} checks passed.{C_RESET}")
    print(f"{C_BOLD}{C_CYAN}----------------------------------------------------------------{C_RESET}")

    if passed_checks == total_checks:
        print(f"\n{C_BOLD}{C_GREEN}ðŸŒŸ ALL CHECKS PASSED PERFECTLY! ðŸŒŸ{C_RESET}")
        print("Your Week 5 sprint challenge is ready for submission.")
        print(f"\n{C_BOLD}Final steps to submit:{C_RESET}")
        print("  1. git add .")
        print('  2. git commit -m "feat(week05): complete advanced exploratory data analysis and outlier capping"')
        print("  3. git push origin main")
        print("  4. Submit your GitHub fork URL on DSC Nexus:")
        print("     https://dsc-nexus.onrender.com (/modules -> Week 5)\n")
    else:
        print(f"\n{C_YELLOW}[!] {total_checks - passed_checks} check(s) remaining.{C_RESET}")
        print("Complete the TODOs in eda_tasks.py and run 'python verify_submission.py' again.\n")

if __name__ == "__main__":
    main()
