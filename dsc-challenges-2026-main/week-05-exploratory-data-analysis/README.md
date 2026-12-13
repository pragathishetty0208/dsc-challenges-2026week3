# ðŸ“Š Week 5 Sprint Challenge: Analytical Storytelling & Advanced Exploratory Data Analysis
> **Track**: Credit Track (2nd Year) & Growth Track (1st Year)  
> **Sprint Period**: Monday, December 14, 2026 â€“ Sunday, December 20, 2026  
> **Deadline**: Sunday, December 20, 2026 @ 11:59 PM IST  
> **Submission Platform**: [DSC Nexus](https://dsc-nexus.onrender.com) (`/modules` â†’ Week 5)

---

## ðŸŽ¯ Learning Objectives
1. **Univariate Distribution Diagnostics**: Master higher-order statistics (skewness, kurtosis, and IQR) to identify departures from Gaussian normality.
2. **Robust Outlier Capping (Winsorization)**: Implement Tukey's Interquartile Range (IQR) fence algorithm to cap severe biometric anomalies without discarding critical observations.
3. **Multivariate Correlation & Clinical Heatmaps**: Compute and interpret multi-feature Pearson correlation matrices to reveal underlying diagnostic associations.
4. **Visual Analytical Storytelling**: Build publication-ready charts using Matplotlib and Seaborn in Jupyter notebooks.

---

## ðŸ“‹ Hands-On Challenge Tasks

### Task 1: Distribution Statistics (`compute_distribution_stats`)
- Calculate `'mean'`, `'median'`, `'std'`, `'skewness'`, and `'iqr'` for the specified numerical column.
- Round all results to 2 decimal places and return as a dictionary.

### Task 2: Tukey IQR Outlier Capping (`detect_and_cap_outliers_iqr`)
- Calculate the 25th percentile ($Q1$) and 75th percentile ($Q3$).
- Compute $IQR = Q3 - Q1$.
- Establish lower and upper fences:
  - $\text{Lower Fence} = Q1 - 1.5 \times IQR$
  - $\text{Upper Fence} = Q3 + 1.5 \times IQR$
- Count the number of data points lying strictly outside this interval.
- Cap/clip the column values to lie within $[\text{Lower Fence}, \text{Upper Fence}]$ in a copy of the DataFrame.
- Return `(capped_df, outliers_count)`.

### Task 3: Correlation Matrix (`calculate_correlation_matrix`)
- Compute the Pearson correlation matrix for the specified numerical columns.
- Round all correlation values to 3 decimal places.
- Verify symmetry and diagonal values ($1.0$).

---

## ðŸ› ï¸ How to Test Your Work

### Option A: Interactive Visual Self-Grader (Recommended)
```bash
# Run inside week-05-exploratory-data-analysis/
python verify_submission.py
```

### Option B: Pytest Test Suite
```bash
pytest test_eda.py -v
```

---

## ðŸš€ How to Submit

```bash
# 1. Stage and commit your work
git add .
git commit -m "feat(week05): complete advanced exploratory data analysis and outlier capping"

# 2. Push to your personal GitHub fork
git push origin main

# 3. Submit your GitHub repository URL on DSC Nexus
# https://dsc-nexus.onrender.com
```

---

## ðŸ’¡ Recommended Learning Sources
- **StatQuest with Josh Starmer**: [Histograms, Skewness & IQR Clearly Explained](https://www.youtube.com/watch?v=qBigTkBLU6g)
- **Derek Banas**: [Seaborn Full Tutorial for Data Science Visualization](https://www.youtube.com/watch?v=6GUZXDef2U0)
- **Scipy Docs**: [Descriptive Statistics & Normal Tests](https://docs.scipy.org/doc/scipy/reference/stats.html)
