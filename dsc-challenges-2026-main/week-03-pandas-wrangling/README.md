# ðŸ¼ Week 3 Sprint Challenge: Production Data Wrangling with Pandas at Scale
> **Track**: Credit Track (2nd Year) & Growth Track (1st Year)  
> **Sprint Period**: Monday, November 30, 2026 â€“ Monday, December 14, 2026  
> **Deadline**: Monday, December 14, 2026 @ 11:59 PM IST  
> **Submission Platform**: [DSC Nexus](https://dsc-nexus.onrender.com) (`/modules` â†’ Week 3)

---

## ðŸŽ¯ Learning Objectives
1. **Memory Profiling & Downcasting**: Understand categorical encodings and numerical precision downcasting (`float64` $\to$ `float32`, `int64` $\to$ `int16`) to compress large datasets by 40%+ in memory.
2. **Production Data Cleaning**: Safely handle real-world dirty data: duplicate records, mixed datetime formats, and uppercase normalization without breaking data pipelines.
3. **Groupby-Aware Imputation**: Prevent data leakage by performing stateful, grouped imputations (forward-filling time-series per device and computing group medians).
4. **Reshaping & Pivot Tables**: Construct multi-dimensional cross-tabulations and summary pivots for rapid executive reporting.

---

## ðŸ“‹ Hands-On Challenge Tasks

### Task 1: Memory Optimization (`optimize_memory`)
- Downcast `float64` columns (`'temperature'`, `'voltage'`) to `'float32'`.
- Downcast `int64` column (`'error_code'`) to `'int16'`.
- Convert low-cardinality string columns (`'status'`, `'operating_mode'`) to `'category'`.
- Calculate and return `(optimized_dataframe, percentage_reduction)`. Must achieve $\ge 40\%$ reduction!

### Task 2: Cleaning & Groupby Imputation (`clean_and_impute`)
- Parse `'timestamp'` into `datetime64` using `pd.to_datetime(df['timestamp'], format='mixed')`.
- Normalize `'status'` to uppercase strings (e.g. `'online'` $\to$ `'ONLINE'`).
- Drop all duplicate rows.
- Impute missing `'temperature'` values using forward-fill (`ffill()`) within each `device_id` group, filling any leading NaNs with the overall temperature median.
- Impute missing `'voltage'` values using the median voltage of each `device_id`.
- Ensure 0 missing values remain across the entire dataset!

### Task 3: Device Summary Pivot Table (`build_device_pivot`)
- Construct a pivot table:
  - **Index**: `'operating_mode'`
  - **Columns**: `'status'`
  - **Values**: `'temperature'`
  - **Aggregation**: `'mean'` (rounded to 2 decimal places)
  - Fill missing cells with `0.0`.

---

## ðŸ› ï¸ How to Test Your Work

### Option A: Interactive Visual Self-Grader (Recommended)
```bash
# Run inside week-03-pandas-wrangling/
python verify_submission.py
```

### Option B: Pytest Test Suite
```bash
pytest test_wrangling.py -v
```

---

## ðŸš€ How to Submit

```bash
# 1. Stage and commit your work
git add .
git commit -m "feat(week03): complete production pandas wrangling pipeline"

# 2. Push to your personal GitHub fork
git push origin main

# 3. Submit your GitHub repository URL on DSC Nexus
# https://dsc-nexus.onrender.com
```

---

## ðŸ’¡ Recommended Learning Sources
- **Keith Galli (freeCodeCamp)**: [Pandas Data Science Tutorial](https://www.youtube.com/watch?v=vmEHCJofslg)
- **Corey Schafer**: [Pandas Playlist (Grouping, Aggregating, Cleaning)](https://www.youtube.com/watch?v=zyGfEC3JGEA&list=PL-osiE80TeTsWRelnMwandwnSX7LnKr88)
- **Official Docs**: [Modern Pandas & Performance Best Practices](https://pandas.pydata.org/pandas-docs/stable/user_guide/scale.html)


---

## Week 3 Production-Scale E-Commerce Extension

The original Week 3 telemetry exercises are preserved. A production-scale
e-commerce implementation has also been added to satisfy the extended sprint
brief.

### Files added

- `data/ecommerce_raw_200k.csv` — 201,000-row intentionally messy raw dataset.
- `production_pipeline.py` — complete ingestion, cleaning, imputation,
  memory optimization, retention, melt, pivot, and Parquet-export pipeline.
- `test_production_pipeline.py` — automated checks for the extended challenge.
- `outputs/` — generated analytical artifacts are written here when the
  pipeline is run.

### Extended requirements covered

1. **200,000+ raw rows:** the included raw CSV contains 201,000 rows.
2. **Memory optimization:** numeric columns are downcast and repeated strings
   are converted to `category`; the pipeline asserts a minimum 50% reduction.
3. **Cleaning:** whitespace is stripped, corrupted timestamps are coerced and
   removed, duplicates are dropped, and numeric gaps are filled with
   product-category medians with a global-median fallback.
4. **Retention:** monthly customer activity is grouped with
   `groupby(["customer_id", pd.Grouper(freq="M")])`, then previous-month
   retention is calculated.
5. **Reshaping:** `pd.melt()` converts the selected sales metrics from wide to
   long format.
6. **Multi-level pivot:** a two-level `city × product_category` pivot is built.
7. **Apache Parquet:** four Parquet outputs are exported with `pyarrow`.

### Run the extended pipeline

From `week-03-pandas-wrangling/`:

```bash
pip install -r ../../requirements.txt
python production_pipeline.py
pytest test_production_pipeline.py -v
```

The run creates:

- `outputs/ecommerce_cleaned_optimized.parquet`
- `outputs/monthly_customer_retention.parquet`
- `outputs/ecommerce_metrics_long.parquet`
- `outputs/multi_level_sales_pivot.parquet`
- `outputs/pipeline_report.json`

The included raw dataset is synthetic but intentionally corrupted to reproduce
the required real-world cleaning and optimization workflow without relying on
an external download.
