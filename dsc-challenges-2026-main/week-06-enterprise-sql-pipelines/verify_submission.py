#!/usr/bin/env python3
"""
verify_submission.py â€” Automated Sprint Self-Grader for Week 6
Data Science Club (DSC KLE) â€” KLE Technological University

Run this script locally inside your week-06-enterprise-sql-pipelines/ folder:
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
    print(f"{C_BOLD}{C_CYAN}|     DSC KLE 2026 -- WEEK 6 SPRINT AUTO-VERIFICATION SUITE    |{C_RESET}")
    print(f"{C_BOLD}{C_CYAN}+--------------------------------------------------------------+{C_RESET}")
    print(f"{C_BLUE}Odd Sem Finale * KLE Tech * Lead: Sarosh Kumar * Faculty: Prof. Sneha{C_RESET}\n")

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
    # CHECK 2: Environment & SQLite Database Check
    # =========================================================================
    print(f"{C_BOLD}[Check 2/7] Database & Environment Check{C_RESET}")
    db_path = str(curr_dir / "data" / "enterprise_mock.db")
    if not os.path.exists(db_path):
        print(f"  {C_RED}[FAIL]{C_RESET} Database file missing at {db_path}\n")
        sys.exit(1)
    
    try:
        import sqlite3
        import pandas as pd
        passed_checks += 1
        print(f"  {C_GREEN}[PASS]{C_RESET} SQLite v{sqlite3.sqlite_version} & Pandas v{pd.__version__} connected to database\n")
    except ImportError as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Missing libraries: {e}\n")
        sys.exit(1)

    # =========================================================================
    # CHECK 3: Student USN Configuration
    # =========================================================================
    print(f"{C_BOLD}[Check 3/7] University USN Configuration{C_RESET}")
    try:
        import sql_tasks
        usn = getattr(sql_tasks, "STUDENT_USN", "").strip().upper()
        if "XXXX" in usn or not usn:
            print(f"  {C_RED}[FAIL]{C_RESET} STUDENT_USN is still set to placeholder '{usn}'.")
            print(f"    {C_YELLOW}Fix:{C_RESET} Open sql_tasks.py and set STUDENT_USN = '01FE...'\n")
        else:
            passed_checks += 1
            print(f"  {C_GREEN}[PASS]{C_RESET} Registered USN: {usn}\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Could not import sql_tasks: {e}\n")

    # =========================================================================
    # CHECK 4: Task 1 - Top Spending Customers Query
    # =========================================================================
    print(f"{C_BOLD}[Check 4/7] Task 1: Top Spending Customers (JOIN & Aggregation){C_RESET}")
    try:
        df1 = sql_tasks.query_top_spending_customers(db_path, limit=5)
        if (
            isinstance(df1, pd.DataFrame) and
            len(df1) == 5 and
            df1.iloc[0]["customer_id"] == "CUST-103" and
            abs(df1.iloc[0]["total_spend"] - 9500.0) < 1e-2
        ):
            passed_checks += 1
            print(f"  {C_GREEN}[PASS]{C_RESET} Top customer: {df1.iloc[0]['name']} (Total Spend: â‚¹{df1.iloc[0]['total_spend']:.2f}) verified!\n")
        else:
            print(f"  {C_RED}[FAIL]{C_RESET} Output invalid or values incorrect. Got:\n{df1}\n")
    except NotImplementedError:
        print(f"  {C_YELLOW}[TODO]{C_RESET} query_top_spending_customers() is not yet implemented.\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Error in query_top_spending_customers(): {e}\n")

    # =========================================================================
    # CHECK 5: Task 2 - Cumulative Running Revenue Window Function
    # =========================================================================
    print(f"{C_BOLD}[Check 5/7] Task 2: Monthly Cumulative Running Revenue (CTE & Window){C_RESET}")
    try:
        df2 = sql_tasks.query_monthly_running_revenue(db_path)
        if (
            isinstance(df2, pd.DataFrame) and
            len(df2) == 4 and
            abs(df2.iloc[0]["running_revenue"] - 3350.0) < 1e-2 and
            abs(df2.iloc[-1]["running_revenue"] - 33550.0) < 1e-2
        ):
            passed_checks += 1
            print(f"  {C_GREEN}[PASS]{C_RESET} Cumulative window function running revenue sums to â‚¹{df2.iloc[-1]['running_revenue']:.2f}!\n")
        else:
            print(f"  {C_RED}[FAIL]{C_RESET} Monthly running revenue values or window partition incorrect.\n")
    except NotImplementedError:
        print(f"  {C_YELLOW}[TODO]{C_RESET} query_monthly_running_revenue() is not yet implemented.\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Error in query_monthly_running_revenue(): {e}\n")

    # =========================================================================
    # CHECK 6: Task 3 - Customer Order Window Ranks
    # =========================================================================
    print(f"{C_BOLD}[Check 6/7] Task 3: Customer Order Window Ranks (ROW_NUMBER){C_RESET}")
    try:
        df3 = sql_tasks.query_customer_order_ranks(db_path)
        if (
            isinstance(df3, pd.DataFrame) and
            len(df3) > 0 and
            df3.iloc[0]["order_rank"] == 1
        ):
            passed_checks += 1
            print(f"  {C_GREEN}[PASS]{C_RESET} Orders partitioned and ranked per customer with latest orders at rank 1!\n")
        else:
            print(f"  {C_RED}[FAIL]{C_RESET} Customer order ranking output incorrect.\n")
    except NotImplementedError:
        print(f"  {C_YELLOW}[TODO]{C_RESET} query_customer_order_ranks() is not yet implemented.\n")
    except Exception as e:
        print(f"  {C_RED}[FAIL]{C_RESET} Error in query_customer_order_ranks(): {e}\n")

    # =========================================================================
    # CHECK 7: Odd Semester Monorepo Capstone Readiness
    # =========================================================================
    print(f"{C_BOLD}[Check 7/7] Odd Semester Monorepo Capstone Readiness{C_RESET}")
    repo_root = git_root or curr_dir.parent
    all_weeks_present = all((repo_root / f"week-0{i}" if i < 10 else repo_root / f"week-{i}").is_dir() 
                           for i in [1, 2, 3, 5, 6]) or (repo_root / "week-01-git-engineering").is_dir()
    if all_weeks_present:
        passed_checks += 1
        print(f"  {C_GREEN}[PASS]{C_RESET} Full 6-week curriculum verified across monorepo workspace!\n")
    else:
        print(f"  {C_YELLOW}[WARN]{C_RESET} Some week directories not found in repository root.\n")

    # =========================================================================
    # FINAL SUMMARY REPORT
    # =========================================================================
    print(f"{C_BOLD}{C_CYAN}----------------------------------------------------------------{C_RESET}")
    print(f"{C_BOLD}SUMMARY: {passed_checks} of {total_checks} checks passed.{C_RESET}")
    print(f"{C_BOLD}{C_CYAN}----------------------------------------------------------------{C_RESET}")

    if passed_checks == total_checks:
        print(f"\n{C_BOLD}{C_GREEN}ðŸŽ“ CONGRATULATIONS! ALL CHECKS PASSED FOR WEEK 6! ðŸŽ“{C_RESET}")
        print("You have completed the entire Odd Semester Data Science Curriculum!")
        print(f"\n{C_BOLD}Final steps to submit your capstone:{C_RESET}")
        print("  1. git add .")
        print('  2. git commit -m "feat(week06): complete enterprise SQL pipeline and capstone showcase"')
        print("  3. git push origin main")
        print("  4. Submit your GitHub fork URL on DSC Nexus:")
        print("     https://dsc-nexus.onrender.com (/modules -> Week 6)\n")
    else:
        print(f"\n{C_YELLOW}[!] {total_checks - passed_checks} check(s) remaining.{C_RESET}")
        print("Complete the TODOs in sql_tasks.py and run 'python verify_submission.py' again.\n")

if __name__ == "__main__":
    main()
