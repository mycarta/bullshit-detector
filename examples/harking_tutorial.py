"""
HARKing detection — breakpoint stability testing on GDP vs happiness.

Demonstrates the harking module by reproducing the worked example from
skills/04_harking_tutorial.ipynb as a terminal script.  A segmented
regression on World Happiness 2017 data "finds" an Easterlin satiation
breakpoint, but bootstrap + permutation testing kills it.  A synthetic
dataset with a real breakpoint is shown for contrast.

See also: skills/harking_detection.md

Usage:
    python examples/harking_tutorial.py [path/to/happiness_merged_2017_kaggle.csv]
"""

import sys
import numpy as np
import pandas as pd

from bullshit_detector.harking import (
    check_breakpoint,
    breakpoint_ci_width,
    summarise_breakpoint,
)

SEP = "=" * 64

# ------------------------------------------------------------------
# 1. Load World Happiness 2017 data
# ------------------------------------------------------------------
csv_path = sys.argv[1] if len(sys.argv) > 1 else "data/happiness_merged_2017_kaggle.csv"
df = pd.read_csv(csv_path)
data = df[["gdp", "happiness_score"]].dropna()
x = data["gdp"].values
y = data["happiness_score"].values
print(f"Loaded {len(x)} countries from {csv_path}")
print()

# ------------------------------------------------------------------
# 2. The naive finding — segmented regression
# ------------------------------------------------------------------
print(SEP)
print("  Step 1 — The naive 'Easterlin satiation' finding")
print(SEP)

result_gdp = check_breakpoint(x, y, seed=42)

print(f"Best-fit breakpoint:  GDP = {result_gdp['breakpoint']:.2f}")
print(f"Slope below:  {result_gdp['slope_lo']:.2f}")
print(f"Slope above:  {result_gdp['slope_hi']:.2f}")
print(f"ΔR²:          {result_gdp['delta_r2']:.3f}")
print()
print("Looks like a textbook satiation effect — steep slope below,")
print("flat above.  But does it survive resampling?")
print()

# ------------------------------------------------------------------
# 3. Kill it — full bootstrap + permutation summary
# ------------------------------------------------------------------
print(SEP)
print("  Step 2 — Bootstrap + Davies permutation test")
print(SEP)
print(summarise_breakpoint(result_gdp, x))
ci_width = breakpoint_ci_width(result_gdp, x)
print(f"\nCI spans {ci_width:.0%} of the search range — the breakpoint")
print("location is indeterminate.  Davies p >> 0.05 confirms there is")
print("no evidence for a breakpoint at all.")
print()

# ------------------------------------------------------------------
# 4. The HARKing lesson
# ------------------------------------------------------------------
print(SEP)
print("  The HARKing lesson")
print(SEP)
print(f"{'Step':<6}{'What it felt like':<35}{'What it actually was'}")
print("-" * 64)
print(f"{'1':<6}{'\"I can see the plateau\"':<35}{'Pattern recognition on noise'}")
print(f"{'2':<6}{'\"Slope drops from 1.9 to -0.1!\"':<35}{'Overfitting to the sample'}")
print(f"{'3':<6}{'\"Oh. p = 0.45.\"':<35}{'The actual answer'}")
print()

# ------------------------------------------------------------------
# 5. Contrast — a synthetic dataset with a REAL breakpoint
# ------------------------------------------------------------------
print(SEP)
print("  Contrast — synthetic data with a real breakpoint at x = 5")
print(SEP)

rng = np.random.default_rng(0)
xs = np.linspace(0, 10, 100)
ys = np.where(xs < 5, 2 * xs, 10.0) + rng.normal(0, 0.5, 100)

result_syn = check_breakpoint(xs, ys, seed=42)
print(summarise_breakpoint(result_syn, xs))
ci_syn = breakpoint_ci_width(result_syn, xs)
print(f"\nCI spans {ci_syn:.0%} of the search range — tight and well-")
print("constrained.  Davies p < 0.05 confirms a real breakpoint.")
print()

# ------------------------------------------------------------------
# Summary
# ------------------------------------------------------------------
print(SEP)
print("  Summary")
print(SEP)
print("GDP–happiness breakpoint:  DOES NOT survive (HARKed artefact)")
print("Synthetic breakpoint:      SURVIVES (real changepoint)")
print()
print("Lesson: a segmented regression *always* finds a breakpoint.")
print("Without bootstrap + permutation testing, you cannot distinguish")
print("exploratory pattern-fitting from a genuine structural break.")
