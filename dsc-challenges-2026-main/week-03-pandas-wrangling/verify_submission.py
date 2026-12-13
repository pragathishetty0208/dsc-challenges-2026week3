#!/usr/bin/env python3
"""
verify_submission.py â€” Automated Sprint Self-Grader for Week 3
Data Science Club (DSC KLE) â€” KLE Technological University

Run this script locally inside your week-03-pandas-wrangling/ folder:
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
    print(f"{C_BOLD}{C_CYAN}|     DSC KLE 2026 -- WEEK 3 SPRINT AUTO-VERIFICATION SUITE    |{C_RESET}")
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
    # CHECK 2: Pandas & NumPy Environment Check
    # =========================================================================
    print(f"{C_BOLD}[Check 2/7] Pandas & NumPy Environment Check{C_RESET}")
    try:
        import pandas as pd
        import numpy as np
        passed_checks += 1
        print(f"  {C_GREEN}[PASS]{C_RESET} Pandas (v{pd.__version__}) & NumPy (v{np.__version__}) ready\n")
    except ImportError as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Missing dependencies: {e}")
        print(f"    {C_YELLOW}Fix by running:{C_RESET} pip install -r ../requirements.txt\n")
        sys.exit(1)

    # Load dataset
    data_path = curr_dir / "data" / "telemetry_raw.csv"
    if not data_path.exists():
        print(f"  {C_RED}[FAIL]{C_RESET} Missing data file at {data_path}\n")
        sys.exit(1)
    raw_df = pd.read_csv(data_path)

    # =========================================================================
    # CHECK 3: Student USN Configuration
    # =========================================================================
    print(f"{C_BOLD}[Check 3/7] University USN Configuration{C_RESET}")
    try:
        import wrangling_tasks
        usn = getattr(wrangling_tasks, "STUDENT_USN", "").strip().upper()
        if "XXXX" in usn or not usn:
            print(f"  {C_RED}[FAIL]{C_RESET} STUDENT_USN is still set to placeholder '{usn}'.")
            print(f"    {C_YELLOW}Fix:{C_RESET} Open wrangling_tasks.py and set STUDENT_USN = '01FE...'\n")
        else:
            passed_checks += 1
            print(f"  {C_GREEN}[PASS]{C_RESET} Registered USN: {usn}\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Could not import wrangling_tasks: {e}\n")

    # =========================================================================
    # CHECK 4: Task 1 - Memory Optimization
    # =========================================================================
    print(f"{C_BOLD}[Check 4/7] Task 1: Memory Downcasting (>=40% reduction){C_RESET}")
    try:
        df_opt, pct = wrangling_tasks.optimize_memory(raw_df)
        if isinstance(df_opt, pd.DataFrame) and isinstance(pct, (int, float)) and pct >= 40.0:
            passed_checks += 1
            print(f"  {C_GREEN}[PASS]{C_RESET} Successfully achieved {pct:.2f}% memory reduction!\n")
        else:
            print(f"  {C_RED}[FAIL]{C_RESET} Memory reduction was {pct:.2f}% (Expected >=40.0%). Check dtypes.\n")
    except NotImplementedError:
        print(f"  {C_YELLOW}[TODO]{C_RESET} optimize_memory() is not yet implemented.\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Error in optimize_memory(): {e}\n")

    # =========================================================================
    # CHECK 5: Task 2 - Deduplication & Datetime Parsing
    # =========================================================================
    print(f"{C_BOLD}[Check 5/7] Task 2: Deduplication & Datetime Normalization{C_RESET}")
    cleaned = None
    try:
        cleaned = wrangling_tasks.clean_and_impute(raw_df)
        if (
            isinstance(cleaned, pd.DataFrame) and
            len(cleaned) == 1000 and
            pd.api.types.is_datetime64_any_dtype(cleaned["timestamp"]) and
            set(cleaned["status"].unique()).issubset({"ONLINE", "OFFLINE", "STANDBY", "ERROR"})
        ):
            passed_checks += 1
            print(f"  {C_GREEN}[PASS]{C_RESET} 10 duplicate rows dropped, timestamps parsed, status normalized!\n")
        else:
            print(f"  {C_RED}[FAIL]{C_RESET} Shape or format incorrect after clean_and_impute().\n")
    except NotImplementedError:
        print(f"  {C_YELLOW}[TODO]{C_RESET} clean_and_impute() is not yet implemented.\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Error in clean_and_impute(): {e}\n")

    # =========================================================================
    # CHECK 6: Task 2 - Missing Value Imputation
    # =========================================================================
    print(f"{C_BOLD}[Check 6/7] Task 2: Device-Grouped Imputation (0 NaNs){C_RESET}")
    try:
        if cleaned is not None and isinstance(cleaned, pd.DataFrame):
            missing_count = cleaned.isna().sum().sum()
            if missing_count == 0:
                passed_checks += 1
                print(f"  {C_GREEN}[PASS]{C_RESET} Zero missing values remaining across all telemetry fields!\n")
            else:
                print(f"  {C_RED}[FAIL]{C_RESET} Found {missing_count} remaining NaN values after imputation.\n")
        else:
            print(f"  {C_YELLOW}[SKIP]{C_RESET} Waiting for clean_and_impute() to be implemented.\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Error verifying imputation: {e}\n")

    # =========================================================================
    # CHECK 7: Task 3 - Device Summary Pivot Table
    # =========================================================================
    print(f"{C_BOLD}[Check 7/7] Task 3: Multi-dimensional Pivot Table{C_RESET}")
    try:
        if cleaned is not None:
            pivot = wrangling_tasks.build_device_pivot(cleaned)
            if (
                isinstance(pivot, pd.DataFrame) and
                pivot.isna().sum().sum() == 0 and
                len(pivot.index) > 0 and len(pivot.columns) > 0
            ):
                passed_checks += 1
                print(f"  {C_GREEN}[PASS]{C_RESET} Pivot table constructed ({pivot.shape[0]}x{pivot.shape[1]}) with mean aggregations!\n")
            else:
                print(f"  {C_RED}[FAIL]{C_RESET} Pivot table output invalid or contains NaNs.\n")
        else:
            print(f"  {C_YELLOW}[SKIP]{C_RESET} Waiting for clean_and_impute() to provide clean inputs.\n")
    except NotImplementedError:
        print(f"  {C_YELLOW}[TODO]{C_RESET} build_device_pivot() is not yet implemented.\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Error in build_device_pivot(): {e}\n")

    # =========================================================================
    # FINAL SUMMARY REPORT
    # =========================================================================
    print(f"{C_BOLD}{C_CYAN}----------------------------------------------------------------{C_RESET}")
    print(f"{C_BOLD}SUMMARY: {passed_checks} of {total_checks} checks passed.{C_RESET}")
    print(f"{C_BOLD}{C_CYAN}----------------------------------------------------------------{C_RESET}")

    if passed_checks == total_checks:
        print(f"\n{C_BOLD}{C_GREEN}ðŸŒŸ ALL CHECKS PASSED PERFECTLY! ðŸŒŸ{C_RESET}")
        print("Your Week 3 sprint challenge is ready for submission.")
        print(f"\n{C_BOLD}Final steps to submit:{C_RESET}")
        print("  1. git add .")
        print('  2. git commit -m "feat(week03): complete production pandas wrangling pipeline"')
        print("  3. git push origin main")
        print("  4. Submit your GitHub fork URL on DSC Nexus:")
        print("     https://dsc-nexus.onrender.com (/modules -> Week 3)\n")
    else:
        print(f"\n{C_YELLOW}[!] {total_checks - passed_checks} check(s) remaining.{C_RESET}")
        print("Complete the TODOs in wrangling_tasks.py and run 'python verify_submission.py' again.\n")

if __name__ == "__main__":
    main()
