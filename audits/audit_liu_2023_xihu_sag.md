# Audit Report: Liu et al. (2023)

**Paper:** Liu, Y., Xie, P., Duan, D., Yao, Y., Liu, P., Li, W., Chen, B., Wang, W., and Hou, J. (2023). "Multiple seismic attributes fusion approach with support vector regression and forward simulation for sand body prediction and sedimentary facies interpretation — A case of the X gas field in Xihu Sag." *Interpretation*, 11(1), SA33–SA45. DOI:10.1190/INT-2021-0213.1

**Audit date:** April 2026  
**Framework:** Kalkomey (1997) spurious correlation screen + Barnes (2006) attribute redundancy assessment  
**Tool:** `bullshit-detector` v0.3.0

---

## 1. Paper Summary

Liu et al. propose a workflow for predicting sand thickness in a marine gas field (the X gas field, Xihu Sag, East China Sea) using Support Vector Regression (SVR) to fuse multiple seismic attributes. The study area has **6 real wells** (T3, X1, X2, X3, X4, X6). The target is sand thickness in formations H5a and H5b of the Huagang Formation, buried below 3000 m.

**Workflow:**

1. Extract 13 seismic surface attributes from poststack seismic data at the 6 well locations.
2. Select the "optimal" attributes by Pearson correlation analysis (threshold: r > 0.6 with sand thickness). Four attributes are selected: RMS amplitude, Maximum Trough Amplitude (MTA), Total Absolute Amplitude (TAA), and Average Trough Amplitude (ATA).
3. Build a forward seismic model using well logs and seismic convolution theory. Insert 16 virtual wells into the forward model and extract synthetic "sand thickness" values.
4. Train an SVR model (RBF kernel) using the 16 virtual wells as training data (seismic attributes → sand thickness).
5. Test the SVR model on the 6 real wells.
6. Use the trained SVR to predict sand thickness across the study area, producing a "fusion attribute" map.

**Reported results:**

- H5a: R² = 0.9276, P < 0.01 (Figure 10a, p. SA42)
- H5b: R² = 0.8597, P < 0.01 (Figure 10b, p. SA42)

**Key claims:**

- The fusion attribute has higher correlation with sand thickness than any individual attribute (p. SA41).
- The method is "reliable and can be applied to sand thickness prediction and sedimentary interpretation" (p. SA44, Conclusion).
- The approach "can be widely used for improving the seismic interpretation quality of the research area with few wells" (Abstract, p. SA33).

**Data availability:** "Data associated with this research are confidential and cannot be released" (p. SA44).

---

## 2. Source Inventory

| Citation | Source type | Full text? | What it supports | Evidence grade | Status | Provenance |
|----------|-----------|-----------|-----------------|---------------|--------|-----------|
| Liu et al. (2023) | Primary | Yes (user-uploaded PDF) | Paper under audit | Direct | Verified | User-uploaded PDF |
| Kalkomey (1997), *The Leading Edge* | Primary | No — implemented via `bullshit-detector` package | Spurious correlation framework | Direct | [PARTIAL — accessed via package implementation, not original paper] | Package documentation |
| Barnes (2006), *CSEG Recorder* 31(3) | Primary | No | Attribute redundancy argument | Direct | [FULL TEXT NOT REVIEWED — cited via briefing document] | Briefing document |
| Shmueli (2010) | Primary | No | Claim-type classification | Contextual / methodological | [FULL TEXT NOT REVIEWED] | System prompt framework |

**Note:** The Kalkomey and Barnes references are invoked as analytical frameworks, not as sources of empirical claims. The statistical computations are reproducible from the Kalkomey equations as implemented in `bullshit-detector`. The Barnes argument (amplitude attributes are redundant transforms) is applied as domain knowledge — a geophysicist can verify this from first principles.

---

## 3. Statistical Audit Results

### 3a. Critical correlation coefficient

At n = 6 wells and α = 0.05 (two-tailed):

$$r_{crit} = 0.8114$$

**Every attribute-to-sand-thickness correlation in Table 2 falls below r_crit.** Not a single one of the 10 reported correlations is statistically significant at the 0.05 level:

| Attribute | r with sand thickness | vs. r_crit = 0.811 | Verdict |
|-----------|----------------------|---------------------|---------|
| MTA | 0.810 | Below | Not significant |
| TAA | 0.652 | Below | Not significant |
| RMS | 0.620 | Below | Not significant |
| ATA | 0.620 | Below | Not significant |
| APA | 0.537 | Below | Not significant |
| MPA | 0.416 | Below | Not significant |
| ARS | 0.237 | Below | Not significant |
| AIP | 0.125 | Below | Not significant |
| AA | 0.084 | Below | Not significant |
| AE | 0.065 | Below | Not significant |

The best individual predictor (MTA, r = 0.810) misses significance by 0.001. Liu et al. used an arbitrary threshold of r > 0.6 for selection — at n = 6, r = 0.6 carries a 21% probability of being spurious for a single attribute.

### 3b. P_spurious (multi-attribute screening)

The probability of finding at least one apparently significant correlation by chance when screening k attributes on n = 6 wells:

| k screened | P(≥1 attr exceeds r_crit by chance) |
|------------|--------------------------------------|
| 1 | 0.050 |
| 4 | 0.185 |
| 10 | 0.401 |
| 13 | 0.487 |

At their selection threshold of r > 0.6 (much lower than r_crit), the false-discovery probability is far worse:

- P_spurious(r = 0.6, n = 6, k = 13) = **0.952** — near certainty that at least one attribute exceeds r = 0.6 by chance alone.

### 3c. Confidence intervals (n = 6 real wells)

| Metric | r | 95% CI | Crosses zero? |
|--------|---|--------|---------------|
| H5a fusion (R² = 0.9276) | 0.963 | (0.694, 0.996) | No |
| H5b fusion (R² = 0.8597) | 0.927 | (0.467, 0.992) | No |
| MTA–ST (Table 2) | 0.810 | (−0.005, 0.978) | **Yes** |
| RMS–ST (Table 2) | 0.620 | (−0.386, 0.952) | **Yes** |
| TAA–ST (Table 2) | 0.652 | (−0.339, 0.957) | **Yes** |

The individual attribute correlations used for selection all have confidence intervals that span zero. The fusion R² values have CIs that don't cross zero, but this is the result evaluated on the same 6 wells — the model was trained on virtual wells derived from the same seismic data (see Section 5 on circularity).

### 3d. Effect of counting virtual wells (invalid but instructive)

If the 16 virtual wells are treated as independent observations (they are not), the picture changes dramatically:

| n | k | r | P_spurious |
|---|---|---|-----------|
| 6 (real only) | 4 | 0.81 | 0.188 |
| 6 (real only) | 13 | 0.81 | 0.492 |
| 16 (virtual training) | 4 | 0.81 | 0.001 |
| 16 (virtual training) | 13 | 0.81 | 0.002 |
| 22 (all) | 4 | 0.81 | 0.000 |
| 22 (all) | 13 | 0.81 | 0.000 |

This contrast illustrates why the virtual well strategy is appealing — and why it is misleading. Virtual wells change the statistical test from "fail" to "pass," but they do not add independent geological information.

---

## 4. Attribute Redundancy Analysis (Barnes 2006 framework)

### 4a. The 13 attributes

The paper states 13 seismic surface attributes were calculated (p. SA37), but Table 2 shows only 10 (plus sand thickness). Three attributes are unaccounted for — presumably computed, screened, and discarded, but their identities and correlations are not reported. This means the actual k for the screening step may be larger than 13.

Of the 10 shown, all but one (AIP — average instantaneous phase) are amplitude-derived:

**Amplitude-based (9 of 10):** RMS, MTA, MPA, TAA, AA, APA, ATA, ARS, AE

These are all transforms of the same underlying seismic amplitude trace. They measure slightly different statistical summaries (root-mean-square, maximum, average, total, energy = amplitude²) of the same physical quantity. Per Barnes (2006), stacking multiple amplitude attributes does not add independent information — it inflates apparent predictive power.

**Phase-based (1 of 10):** AIP (average instantaneous phase)

This is the only attribute measuring a different physical property. It was not selected (r = 0.125 with sand thickness).

### 4b. The 4 selected attributes

| Selected attribute | Physical basis | Correlation with ST |
|-------------------|----------------|-------------------|
| RMS (root-mean-square amplitude) | Amplitude level | 0.620 |
| MTA (maximum trough amplitude) | Amplitude peak | 0.810 |
| TAA (total absolute amplitude) | Cumulative amplitude | 0.652 |
| ATA (average trough amplitude) | Amplitude level | 0.620 |

**All four are amplitude-derived.** They carry essentially the same physical information with minor mathematical variations.

### 4c. Inter-correlations among selected attributes

| Pair | Inter-correlation | Assessment |
|------|------------------|------------|
| RMS–ATA | **0.996** | Effectively identical |
| RMS–TAA | 0.866 | Highly redundant |
| ATA–TAA | 0.866 | Highly redundant |
| ATA–MTA | 0.886 | Highly redundant |
| RMS–MTA | 0.621 | Moderately correlated |
| MTA–TAA | 0.672 | Moderately correlated |

**RMS and ATA are the same measurement** (r = 0.996). Including both as separate predictors adds no independent information but increases apparent model complexity.

### 4d. Effective independent predictors

Grouping by redundancy:

- **Group A:** RMS ≈ ATA (r = 0.996) → count as 1
- **Group B:** TAA — correlated with Group A (r ≈ 0.87) but partially independent → count as 0.5
- **Group C:** MTA — most independent (r ≈ 0.62–0.67 with others) → count as 1

**k_eff ≈ 2** (generously 3)

Even at k_eff = 2, P_spurious(r = 0.81, n = 6, k = 2) = 0.099 — roughly a 10% chance of being entirely spurious. This is for the best available r value; the other selected attributes have lower correlations that are more likely spurious.

---

## 5. Virtual Wells Assessment — Independent Data or Circular?

### 5a. How virtual wells are created

Per the paper (p. SA37–SA41):

1. A lithologic model (sand/mud distribution) is built between wells T3 and X2 using well log interpretation and the original seismic data.
2. The model is iteratively revised until its forward seismic response approximately matches the original poststack seismic data (Figures 7–8).
3. 16 virtual wells are inserted into this forward model at 90 m spacing.
4. Sand thickness values at virtual well locations are extracted from the model.
5. Seismic attributes at virtual well locations are extracted from the original seismic data.

### 5b. The circularity

The virtual wells' "sand thickness" values come from a lithologic model that was tuned to match the original seismic data. The seismic attributes used as SVR predictors are extracted from that same original seismic data.

This means:

- **Input (predictors):** Seismic attributes from the original seismic volume
- **Labels (target):** Sand thickness from a model calibrated to match the original seismic volume

The SVR is being trained to learn a mapping from seismic attributes → sand thickness, where the sand thickness was itself derived from the seismic attributes (mediated through the forward model). This is circular: the model is learning a relationship that was baked in during model construction.

### 5c. Why the test set doesn't fix this

The 6 real wells are used as the test set. But:

1. The forward model was built using well log interpretations from these same wells (T3 and X2 are explicitly mentioned as anchors — p. SA39).
2. The attribute selection was done using correlations at these same 6 wells (Table 2).
3. The 6 wells are therefore not held-out from the workflow — they informed both the forward model and the attribute selection.

A valid test would require wells that were not used in any step of model construction. No such wells exist in this study.

---

## 6. Domain Assessment

### 6a. Physical motivation of predictors

All 4 selected attributes are amplitude-based. In general, amplitude attributes correlate with sand thickness because thicker sand bodies produce stronger impedance contrasts and therefore larger seismic amplitudes. This is a physically reasonable relationship.

However, the physical relationship operates through a single mechanism (impedance contrast → amplitude), so all amplitude attributes are measuring the same underlying effect with minor variations. Combining them in an SVR does not capture additional physics — it captures additional noise.

### 6b. Claim-type analysis (Shmueli 2010)

| Claim in paper | Claim type | Evidence provided | Assessment |
|----------------|-----------|-------------------|------------|
| "Fusion attribute has higher correlation with sand thickness" (p. SA41) | Descriptive | R² values from Figure 10 | Evaluated on n = 6 with circular training data. Not statistically meaningful. |
| "Method is reliable and can be applied to sand thickness prediction" (Conclusion, p. SA44) | Predictive | Same R² values | No independent validation. Predictive claim requires out-of-sample testing on data not used in any model-building step. |
| "Approach can be widely used for improving seismic interpretation quality" (Abstract) | Predictive (generalized) | One case study | No evidence of transferability. Single-case descriptive study cited as general method. |

The paper makes predictive and generalizable claims based on descriptive evidence from a circular workflow. This is a claim-type mismatch: the evidence (such as it is) describes a pattern in one dataset; it does not demonstrate that the method predicts in new contexts.

### 6c. Data availability

The data are confidential and unreleased. Independent reproduction is impossible. This is common in industry-academic partnerships and is not itself a criticism, but it means the statistical properties of the data must be evaluated entirely from what the paper reports — making the audit of reported numbers all the more important.

---

## 7. Self-Consistency: Did Liu et al. Follow Their Own Criteria?

The paper states three principles for attribute selection (p. SA37):

1. "Select the attributes that have no significant correlation" [between attributes]
2. "Select the attributes correlated well with the target parameters"
3. "Remove attributes with noise information"

**Principle 1 check:** Of the 6 pairwise correlations among the 4 selected attributes, 4 exceed r_crit (0.811):

| Pair | r | Violates Principle 1? |
|------|---|----------------------|
| RMS–ATA | 0.996 | **Yes** |
| RMS–TAA | 0.866 | **Yes** |
| ATA–TAA | 0.866 | **Yes** |
| ATA–MTA | 0.886 | **Yes** |
| RMS–MTA | 0.621 | No |
| TAA–MTA | 0.672 | No |

The paper violates its own first stated principle for attribute selection. RMS and ATA, with an inter-correlation of 0.996, are functionally the same variable. Selecting both directly contradicts the stated goal of avoiding redundancy.

**Principle 2 check:** Only MTA (r = 0.810) approaches statistical significance with sand thickness. The other three selected attributes (r = 0.620, 0.620, 0.652) are well below r_crit = 0.811 and cannot be distinguished from noise at n = 6.

---

## 8. Overall Verdict

The paper fails on **five independent checks**, any one of which is sufficient to invalidate the claimed results:

| Check | Result | Severity |
|-------|--------|----------|
| **Self-consistency** (Principle 1) | RMS–ATA = 0.996; 4 of 6 attribute pairs violate their own selection criterion | Fatal |
| **Kalkomey screen** (spurious correlation) | No attribute is individually significant at n = 6; P_spurious with screening = 0.49–0.95 | Fatal |
| **Confidence intervals** | All single-attribute CIs cross zero at n = 6 | Fatal |
| **Virtual wells** (data independence) | Circular: labels derived from seismic data, predicted by seismic attributes | Fatal |
| **Attribute redundancy** (Barnes) | 4 selected attributes ≈ 2 independent measurements; all amplitude-based | Serious |

### The fundamental problem

The paper applies a methodology designed for large datasets (multivariate SVR with multiple attributes) to a problem with n = 6 independent observations. The virtual well strategy obscures but does not fix the sample size limitation — it creates additional data points that carry no independent geological information.

At n = 6, with any number of amplitude attributes, the honest conclusion is: *the data are insufficient for multivariate statistical methods.* The appropriate approach for 6 wells is geological reasoning — depositional models, analog studies, stratigraphic correlation — not machine learning. This is not a criticism of the authors' competence; it is a recognition that the tool does not fit the problem.

### What the peer review should have caught

The *Interpretation* journal (SEG/AAPG) review process did not flag:

- The r_crit threshold for n = 6 (a standard check since Kalkomey 1997, published in The Leading Edge — an SEG journal)
- The RMS–ATA correlation of 0.996 visible in Table 2
- The circularity of training on forward-model-derived data and testing on the model's anchor wells

These are checkable from the paper alone, without access to the confidential data.

---

## Appendix: Computational Results

```
r_crit (n=6, alpha=0.05 two-tailed): 0.8114

P_spurious (r=0.81, n=6):
  k=1:  0.0507
  k=4:  0.1880
  k=13: 0.4917

P_spurious (r=0.60, n=6):
  k=1:  0.2080
  k=13: 0.9518

95% Confidence Intervals (n=6):
  H5a fusion r=0.963: (0.694, 0.996)
  H5b fusion r=0.927: (0.467, 0.992)
  MTA-ST     r=0.810: (-0.005, 0.978)  ← crosses zero
  RMS-ST     r=0.620: (-0.386, 0.952)  ← crosses zero
  TAA-ST     r=0.652: (-0.339, 0.957)  ← crosses zero

Effective independent predictors among 4 selected: k_eff ≈ 2
P_spurious (r=0.81, n=6, k_eff=2): 0.0989
```

Computed with `bullshit-detector` v0.3.0, implementing Kalkomey (1997) equations.
