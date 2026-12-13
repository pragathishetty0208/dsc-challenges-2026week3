# ðŸ—„ï¸ Week 6 Sprint Challenge: Enterprise SQL Pipelines & Odd Sem Final Showcase
> **Track**: Credit Track (2nd Year) & Growth Track (1st Year)  
> **Sprint Period**: Monday, December 21, 2026 â€“ Sunday, December 27, 2026  
> **Deadline**: Sunday, December 27, 2026 @ 11:59 PM IST  
> **Submission Platform**: [DSC Nexus](https://dsc-nexus.onrender.com) (`/modules` â†’ Week 6)

---

## ðŸŽ¯ Learning Objectives
1. **Relational Data Modeling & Joins**: Execute multi-table inner and outer joins across normalized enterprise customer and transaction schemas.
2. **Common Table Expressions (CTEs)**: Structure readable, modular SQL data transformations using `WITH cte_name AS (...)`.
3. **Advanced Window Functions**: Implement running totals and partition ranking using `SUM(...) OVER (ORDER BY ... ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)` and `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY ...)`.
4. **Odd Semester Capstone Showcase**: Prepare your complete monorepo repository with all 6 sprint milestones for peer review and club faculty certification.

---

## ðŸ“‹ Hands-On Challenge Tasks

### Task 1: Top Spending Customers (`query_top_spending_customers`)
- Join `customers` and `orders` on `customer_id`.
- Filter for completed orders (`o.status = 'COMPLETED'`).
- Group by customer and compute:
  - `total_spend`: `ROUND(SUM(o.amount), 2)`
  - `order_count`: `COUNT(o.order_id)`
- Sort by `total_spend` descending and limit to top `N` records.

### Task 2: Monthly Cumulative Running Revenue (`query_monthly_running_revenue`)
- Use a Common Table Expression (CTE) to aggregate monthly revenue:
  - Extract month using `SUBSTR(order_date, 1, 7) AS month`
  - Sum completed amounts per month as `monthly_revenue`
- In the outer query, calculate cumulative running revenue using:
  ```sql
  SUM(monthly_revenue) OVER (ORDER BY month ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_revenue
  ```
- Order chronologically by `month` ascending.

### Task 3: Customer Order Ranks (`query_customer_order_ranks`)
- Partition orders by customer and assign each completed order a rank from newest to oldest:
  ```sql
  ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS order_rank
  ```
- Order results by `customer_id ASC, order_rank ASC`.

---

## ðŸ› ï¸ How to Test Your Work

### Option A: Interactive Visual Self-Grader (Recommended)
```bash
# Run inside week-06-enterprise-sql-pipelines/
python verify_submission.py
```

### Option B: Pytest Test Suite
```bash
pytest test_sql_pipeline.py -v
```

---

## ðŸš€ How to Submit Your Odd Sem Capstone

```bash
# 1. Stage and commit your capstone work
git add .
git commit -m "feat(week06): complete enterprise SQL pipeline and capstone showcase"

# 2. Push to your personal GitHub fork
git push origin main

# 3. Submit your GitHub repository URL on DSC Nexus
# https://dsc-nexus.onrender.com
```

---

## ðŸ’¡ Recommended Learning Sources
- **Alex The Analyst**: [SQL for Data Analytics Full Course](https://www.youtube.com/watch?v=7mz73uXD9DA)
- **Luke Barousse**: [SQL Window Functions Masterclass (PARTITION BY, DENSE_RANK)](https://www.youtube.com/watch?v=Ww71knvhQ-s)
- **SQLite Official**: [Window Function Tutorial & Specifications](https://www.sqlite.org/windowfunctions.html)
