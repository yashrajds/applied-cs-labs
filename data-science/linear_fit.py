"""Ordinary least squares for a tiny educational dataset (standard library only)."""
from math import isfinite

def fit_line(x, y):
    """Return slope, intercept, R²; rejects mismatched, nonfinite or constant x."""
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("x and y need equal lengths of at least two")
    if not all(isfinite(v) for v in list(x) + list(y)):
        raise ValueError("observations must be finite")
    mx, my = sum(x)/len(x), sum(y)/len(y)
    xx = sum((v-mx)**2 for v in x)
    yy = sum((v-my)**2 for v in y)
    if xx == 0:
        raise ValueError("x must have at least two distinct values")
    slope = sum((a-mx)*(b-my) for a,b in zip(x,y))/xx
    intercept = my - slope*mx
    residual = sum((b-(slope*a+intercept))**2 for a,b in zip(x,y))
    r2 = 1-residual/yy if yy else 1.0
    return slope, intercept, r2

if __name__ == "__main__":
    # Fabricated values for demonstration, not empirical observations.
    hours, score = [1,2,3,4,5,6], [51,55,58,64,66,72]
    m, b, r2 = fit_line(hours, score)
    print("Synthetic example")
    print(f"score ≈ {m:.2f} × hours + {b:.2f}; R²={r2:.3f}")
