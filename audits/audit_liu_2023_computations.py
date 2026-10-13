from bullshit_detector import spurious
import math
import sys

sys.stdout.reconfigure(encoding="utf-8")

print("=" * 70)
print("LIU ET AL. (2023) — STATISTICAL AUDIT")
print("=" * 70)

n_real = 6
k_total = 13
k_selected = 4
n_virtual = 16
n_inflated = n_real + n_virtual  # 22

# ============================================================
# 2a. Spurious correlation screen (Kalkomey framework)
# ============================================================
print("\n--- 2a. Spurious correlation screen (Kalkomey framework) ---\n")

r_crit_6 = spurious.r_crit(n=n_real, alpha=0.025)  # two-tailed 0.05
print(f"r_crit (n=6, two-tailed alpha=0.05): {r_crit_6:.4f}")

# Reported correlations from Table 2 (attribute-to-sand-thickness)
correlations_table2 = {
    'RMS-ST': 0.620,
    'MTA-ST': 0.810,
    'MPA-ST': 0.416,
    'TAA-ST': 0.652,
    'AA-ST': 0.084,
    'APA-ST': 0.537,
    'ATA-ST': 0.620,
    'AIP-ST': 0.125,
    'ARS-ST': 0.237,
    'AE-ST': 0.065,
}

print(f"\nAttribute-to-sand-thickness correlations vs r_crit = {r_crit_6:.4f}:")
for attr, r_val in correlations_table2.items():
    status = "PASS" if abs(r_val) >= r_crit_6 else "FAIL (below r_crit)"
    print(f"  {attr}: r = {r_val:.3f} — {status}")

# P_spurious for the best single-attribute correlation
r_best = 0.810  # MTA
print(f"\nP_spurious for best single attribute (MTA, r={r_best}):")
for k in [1, 4, 10, 13]:
    p = spurious.P_spurious(r=r_best, n=n_real, k=k)
    print(f"  k={k:2d}: P_spurious = {p:.4f}")

# What about r_crit itself — what's P_spurious at r_crit?
print(f"\nP_spurious at r = r_crit = {r_crit_6:.4f}:")
for k in [1, 4, 13]:
    p = spurious.P_spurious(r=r_crit_6, n=n_real, k=k)
    print(f"  k={k:2d}: P_spurious = {p:.4f}")

# ============================================================
# 2b. With virtual wells (INVALID but instructive)
# ============================================================
print("\n--- 2b. With virtual wells (INVALID — circular data) ---\n")

r_crit_16 = spurious.r_crit(n=n_virtual, alpha=0.025)
r_crit_22 = spurious.r_crit(n=n_inflated, alpha=0.025)
print(f"r_crit (n=16 virtual training): {r_crit_16:.4f}")
print(f"r_crit (n=22 total):            {r_crit_22:.4f}")
print(f"r_crit (n=6 real only):         {r_crit_6:.4f}")

print(f"\nP_spurious at r=0.81 with inflated n:")
for n_val, label in [(6, "real"), (16, "virtual training"), (22, "all")]:
    for k in [4, 13]:
        p = spurious.P_spurious(r=0.81, n=n_val, k=k)
        print(f"  n={n_val:2d} ({label:17s}), k={k:2d}: P_spurious = {p:.4f}")

# ============================================================
# 2c. Confidence intervals for reported r values  
# ============================================================
print("\n--- 2c. Confidence intervals (n=6 real wells) ---\n")

r_H5a = math.sqrt(0.9276)  # from R² = 0.9276
r_H5b = math.sqrt(0.8597)  # from R² = 0.8597

reported_rs = [
    ("H5a fusion (R²=0.9276)", r_H5a, 6),
    ("H5b fusion (R²=0.8597)", r_H5b, 6),
    ("MTA-ST (Table 2)", 0.810, 6),
    ("RMS-ST (Table 2)", 0.620, 6),
    ("TAA-ST (Table 2)", 0.652, 6),
]

for label, r_val, n in reported_rs:
    ci = spurious.conf_int(r=r_val, n=n)
    crosses_zero = ci[0] <= 0
    print(f"  {label}:")
    print(f"    r = {r_val:.4f}, 95% CI = ({ci[0]:.4f}, {ci[1]:.4f})"
          f"  {'← CROSSES ZERO' if crosses_zero else ''}")

# ============================================================
# 2d. Attribute redundancy
# ============================================================
print("\n--- 2d. Attribute redundancy (Barnes 2006) ---\n")

print("Selected attributes inter-correlations (from Table 2):")
print("  RMS–ATA: 0.996  ← EFFECTIVELY THE SAME MEASUREMENT")
print("  RMS–TAA: 0.866  ← Highly correlated")
print("  TAA–ATA: 0.866  ← Highly correlated")
print("  MTA–ATA: 0.886  ← Highly correlated")
print("  RMS–MTA: 0.621")
print("  MTA–TAA: 0.672")
print()
print("Redundancy groups among 4 selected attributes:")
print("  Group A: RMS ≈ ATA (r=0.996) — count as ONE measurement")
print("  Group B: TAA — correlated with Group A (r~0.87) but partially independent")
print("  Group C: MTA — most independent (r~0.62–0.67 with others)")
print()
print("Effective k_eff ≈ 2 (generously 3)")
print()

for k_eff in [2, 3]:
    p = spurious.P_spurious(r=0.81, n=n_real, k=k_eff)
    print(f"  P_spurious (n=6, k_eff={k_eff}, r=0.81): {p:.4f}")

# ============================================================
# Additional: self-consistency check
# ============================================================
print("\n--- Self-consistency check: Principle 1 violation ---\n")
print("Liu et al. state three principles for attribute selection (p. SA37):")
print('  Principle 1: "select the attributes that have no significant correlation"')
print()
print("Selected attribute pairs and their inter-correlations:")
pairs = [
    ("RMS", "ATA", 0.996),
    ("RMS", "TAA", 0.866),
    ("RMS", "MTA", 0.621),
    ("ATA", "TAA", 0.866),
    ("ATA", "MTA", 0.886),
    ("TAA", "MTA", 0.672),
]
for a, b, r in pairs:
    violation = r > r_crit_6
    print(f"  {a}–{b}: r = {r:.3f}  {'← VIOLATES Principle 1 (r > r_crit)' if violation else ''}")

print(f"\n  r_crit at n=6: {r_crit_6:.4f}")
print(f"  Of 6 attribute pairs, {sum(1 for _,_,r in pairs if r > r_crit_6)} violate their own Principle 1")

# ============================================================
# Summary
# ============================================================
print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)
print(f"""
NUMBERS AT A GLANCE:
  n (real wells):           {n_real}
  k (attributes screened):  {k_total}
  k (attributes selected):  {k_selected}
  k_eff (independent):      ~2
  r_crit (n=6):             {r_crit_6:.4f}
  
  Best single-attr corr:    MTA-ST = 0.810 (just below r_crit)
  P_spurious (n=6, k=13):   {spurious.P_spurious(r=0.81, n=6, k=13):.4f}
  P_spurious (n=6, k=4):    {spurious.P_spurious(r=0.81, n=6, k=4):.4f}
  P_spurious (n=6, k=2):    {spurious.P_spurious(r=0.81, n=6, k=2):.4f}

  Reported R² (H5a):        0.9276 → r = {r_H5a:.4f}
  95% CI at n=6:            {spurious.conf_int(r=r_H5a, n=6)}
  
  Reported R² (H5b):        0.8597 → r = {r_H5b:.4f}  
  95% CI at n=6:            {spurious.conf_int(r=r_H5b, n=6)}

FAILURE MODES:
  1. PRINCIPLE 1 VIOLATION:  RMS–ATA = 0.996 (selected both)
  2. KALKOMEY TRAP:          k ≥ n guarantees spurious fit
  3. MEANINGLESS CIs:        All CIs enormous at n=6
  4. CIRCULAR VALIDATION:    Virtual wells derived from seismic data
  5. ATTRIBUTE REDUNDANCY:   4 selected ≈ 2 independent measurements
""")
