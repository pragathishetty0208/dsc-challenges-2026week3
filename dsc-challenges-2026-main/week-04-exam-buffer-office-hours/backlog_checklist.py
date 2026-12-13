#!/usr/bin/env python3
"""
backlog_checklist.py — Monorepo Progress & Backlog Readiness Audit
Data Science Club (DSC KLE) — KLE Technological University

Run this script locally inside your week-04-exam-buffer-office-hours/ folder:
    python backlog_checklist.py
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

# ANSI colors
C_RESET = "\033[0m"
C_BOLD = "\033[1m"
C_GREEN = "\033[32m"
C_RED = "\033[31m"
C_YELLOW = "\033[33m"
C_CYAN = "\033[36m"
C_BLUE = "\033[34m"

def print_banner():
    print(f"\n{C_BOLD}{C_CYAN}+--------------------------------------------------------------+{C_RESET}")
    print(f"{C_BOLD}{C_CYAN}|     DSC KLE 2026 -- RECRUIT MONOREPO READINESS AUDITOR       |{C_RESET}")
    print(f"{C_BOLD}{C_CYAN}+--------------------------------------------------------------+{C_RESET}")
    print(f"{C_BLUE}Week 4: Minor-2 Academic Pause & Pod Office Hours Buffer Suite{C_RESET}\n")

def find_repo_root():
    curr = Path(__file__).parent.resolve()
    while curr != curr.parent:
        if (curr / ".git").exists() or (curr / "week-01-git-engineering").exists():
            return curr
        curr = curr.parent
    return Path(__file__).parent.parent.resolve()

def check_file_contains_notimplemented(filepath):
    try:
        text = filepath.read_text(encoding="utf-8", errors="replace")
        return "raise NotImplementedError" in text
    except Exception:
        return True

def main():
    print_banner()
    repo_root = find_repo_root()
    print(f"Monorepo Root Detected: {C_BOLD}{repo_root}{C_RESET}\n")

    modules = [
        {
            "name": "Week 1: Modern Git Engineering & Python Fundamentals",
            "dir": repo_root / "week-01-git-engineering",
            "key_files": ["exercises.py", "verify_submission.py"],
            "task_file": "exercises.py"
        },
        {
            "name": "Week 2: High-Performance Vectorized Computing (NumPy)",
            "dir": repo_root / "week-02-numpy-vectorization",
            "key_files": ["vectorized_ops.py", "verify_submission.py"],
            "task_file": "vectorized_ops.py"
        },
        {
            "name": "Week 3: Production Data Wrangling with Pandas at Scale",
            "dir": repo_root / "week-03-pandas-wrangling",
            "key_files": ["wrangling_tasks.py", "verify_submission.py"],
            "task_file": "wrangling_tasks.py"
        }
    ]

    completed_modules = 0

    for i, mod in enumerate(modules, 1):
        mod_dir = mod["dir"]
        print(f"{C_BOLD}[Module {i}/3] {mod['name']}{C_RESET}")
        
        if not mod_dir.exists():
            print(f"  {C_RED}[MISSING]{C_RESET} Directory not found: {mod_dir.name}/\n")
            continue

        all_files_exist = True
        for f in mod["key_files"]:
            p = mod_dir / f
            if not p.exists():
                print(f"  {C_RED}[MISSING FILE]{C_RESET} {f}")
                all_files_exist = False
        
        if not all_files_exist:
            print(f"  {C_YELLOW}[INCOMPLETE]{C_RESET} Missing core files in {mod_dir.name}\n")
            continue

        task_path = mod_dir / mod["task_file"]
        has_todo = check_file_contains_notimplemented(task_path)
        
        if has_todo:
            print(f"  {C_YELLOW}[PENDING BACKLOG]{C_RESET} Tasks in '{mod['task_file']}' still contain NotImplementedError.")
            print(f"    {C_CYAN}Action:{C_RESET} Open {mod_dir.name}/{mod['task_file']} and run its 'verify_submission.py'\n")
        else:
            completed_modules += 1
            print(f"  {C_GREEN}[COMPLETED]{C_RESET} All code implementations populated in '{mod['task_file']}'!\n")

    print(f"{C_BOLD}{C_CYAN}----------------------------------------------------------------{C_RESET}")
    print(f"{C_BOLD}AUDIT SUMMARY: {completed_modules} of {len(modules)} prior sprint modules ready.{C_RESET}")
    print(f"{C_BOLD}{C_CYAN}----------------------------------------------------------------{C_RESET}")

    if completed_modules == len(modules):
        print(f"\n{C_BOLD}{C_GREEN}🎉 EXCELLENT WORK! YOU HAVE ZERO PENDING BACKLOGS! 🎉{C_RESET}")
        print("You are completely caught up with all curriculum milestones.")
        print("Rest well during Minor-2 exams, and see you in Week 5 for Advanced EDA!\n")
    else:
        pending = len(modules) - completed_modules
        print(f"\n{C_YELLOW}[!] You have {pending} module(s) with pending tasks.{C_RESET}")
        print("Take advantage of this exam buffer week and pod office hours to resolve them!\n")

if __name__ == "__main__":
    main()
