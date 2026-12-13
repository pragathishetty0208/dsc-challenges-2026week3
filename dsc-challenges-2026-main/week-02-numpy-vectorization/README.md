# âš¡ Week 2 Sprint Challenge: High-Performance Vectorized Computing with NumPy
> **Track**: Credit Track (2nd Year) & Growth Track (1st Year)  
> **Sprint Period**: Monday, November 30, 2026 â€“ Sunday, December 6, 2026  
> **Deadline**: Sunday, December 6, 2026 @ 11:59 PM IST  
> **Submission Platform**: [DSC Nexus](https://dsc-nexus.onrender.com) (`/modules` â†’ Week 2)

---

## ðŸŽ¯ Learning Objectives
1. **Vectorization vs Loops**: Understand why continuous memory layout (C-contiguous arrays) and SIMD CPU vectorization in NumPy are 50â€“100x faster than standard Python `for` loops.
2. **Broadcasting Mechanics**: Master multi-dimensional array broadcasting without allocating redundant memory copies.
3. **Core ML Mathematical Kernels**: Implement fundamental mathematical building blocks from scratch:
   - Vectorized Euclidean Distance
   - Pairwise Distance Matrix ($N \times N$)
   - Closed-Form Ordinary Least Squares ($\theta = (X^T X)^{-1} X^T y$)
4. **Automated Verification**: Test your work against local unit tests with your personal **USN-seeded checksum**.

---

## ðŸ“‹ Hands-On Challenge Tasks

### Task 1: USN Configuration & Vectorized Euclidean Distance
1. Open `vectorized_ops.py` and replace `"01FEXXXXXXXX"` with your real university USN (e.g. `"01FE25BCS085"`).
2. Look at `euclidean_distance_loop()` (provided as a baseline loop).
3. Implement `euclidean_distance_vectorized(a, b)` without any loops using NumPy operations (e.g. `np.linalg.norm(a - b)`).
4. Run the benchmark: your vectorized function must be at least **15xâ€“20x faster** than the loop on 500,000 numbers!

### Task 2: Pairwise Distance Matrix via Broadcasting
- Implement `pairwise_distance_matrix(X)` which takes $N$ data points of dimension $D$ (shape `(N, D)`) and returns all pairwise Euclidean distances as an $(N, N)$ matrix.
- **Rule**: Must NOT use any Python loops!
- **Hint**: Utilize NumPy broadcasting with `np.newaxis`:
  ```python
  diff = X[:, np.newaxis, :] - X[np.newaxis, :, :]  # Shape: (N, N, D)
  ```

### Task 3: Ordinary Least Squares (OLS) Closed-Form
- Implement `fit_ols(X, y)` to calculate regression weights $\theta$:
  $$\theta = (X^T X)^{-1} X^T y$$
- Use `np.linalg.pinv` (pseudo-inverse for numerical stability) and the matrix multiplication operator `@` or `np.dot`.

---

## ðŸ› ï¸ How to Test Your Work

You have two convenient ways to test your implementation:

### Option A: Interactive Visual Self-Grader (Recommended)
```bash
# Run inside week-02-numpy-vectorization/
python verify_submission.py
```
This tests your Git setup, USN configuration, accuracy, and benchmark speedup with a clear colorized report.

### Option B: Pytest Test Suite
```bash
pytest test_vectorized_ops.py -v
```

---

## ðŸš€ How to Submit

Once all checks pass:

```bash
# 1. Stage and commit your work
git add .
git commit -m "feat(week02): complete high-performance numpy kernels"

# 2. Push to your personal GitHub fork
git push origin main

# 3. Submit your GitHub repository URL on DSC Nexus
# https://dsc-nexus.onrender.com
```

---

## ðŸ’¡ Recommended Learning Sources
- **3Blue1Brown**: [Essence of Linear Algebra: Vectors & Dot Products](https://www.youtube.com/watch?v=fNk_zzaMoSs)
- **Keith Galli (freeCodeCamp)**: [Complete Python NumPy Tutorial](https://www.youtube.com/watch?v=QUT1VHiLmmI)
- **Official Docs**: [NumPy Array Broadcasting Mechanics Guide](https://numpy.org/doc/stable/user/basics.broadcasting.html)
- **Practice**: [100 NumPy Exercises](https://github.com/rougier/numpy-100)
