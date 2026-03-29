# HARKing Detection Skill (Tier 0 / Tier 2–3)

> No code module yet for Checks 1–4 (text-only screening).
> See `harking.py` docstrings for Check 5 (breakpoint resampling).
> Complements `arithmetic_consistency.md` (Tier 1) and
> `spurious_correlation.md` (Tier 2) by catching dishonesty in
> framing rather than arithmetic.

## Purpose

**HARKing** — Hypothesising After the Results are Known — is the
practice of presenting post-hoc hypotheses as if they were a priori
predictions. Unlike fabricated numbers or arithmetic errors,
HARKed findings use real data and correct computations. The
dishonesty is in the framing, not the arithmetic.

This is why GRIM/GRIMMER cannot catch HARKing: the reported
means, standard deviations, and test statistics are genuine. The
numbers are right. The story wrapped around them is wrong.

---

## Tier placement

This skill file spans two tiers:

- **Tier 0 (text screening):** Checks 1–4 below. These require
  only the paper text — no data, no computation. An LLM auditor
  can apply them to any manuscript.
- **Tier 2/3 (data-dependent):** Check 5. Requires summary
  statistics or raw data. Uses functions from the `harking.py`
  module.

---

## Checks

### Check 1: Pre-registration status

Is the study pre-registered? If yes, does the paper cite the
registration (OSF, ClinicalTrials.gov, AsPredicted)?

**If pre-registered:**
- Compare stated hypotheses in the registration against
  hypotheses in the paper.
- Additions, deletions, or rewordings are flags.
- Subtle rewording is common: "We predicted X would increase Y"
  in the registration becomes "We predicted X would be
  associated with Y" in the paper — broadening the hypothesis
  to accommodate unexpected direction.

**If not pre-registered:**
- Not automatic guilt, but note it. The absence of
  pre-registration means the remaining checks become the
  primary defence against HARKing.
- For confirmatory studies published after 2015, the lack of
  pre-registration is itself a yellow flag (Nosek et al. 2018).

### Check 2: Hypothesis-results alignment suspiciously neat

Every stated hypothesis confirmed, no nulls? In a
multi-hypothesis paper, this is statistically improbable
unless hypotheses were written after results.

**What to count:**
- How many hypotheses are stated in the Introduction?
- How many are confirmed in the Results?
- If all confirmed (especially 4+), flag.

**Language tell:** Look for hedged language in the Introduction
that reads like it was reverse-engineered from the Discussion.
"We expected that..." followed by exactly what was found. "Based
on prior theory, we hypothesised..." where the cited theory is
vague enough to accommodate any result.

**Calibration:** A single confirmed hypothesis is normal. Two
out of two is unremarkable. Five out of five, with no nulls, no
partial support, no unexpected directions — that is the
signature of HARKing.

### Check 3: Exploratory analysis presented as confirmatory

Subgroup analyses, interaction effects, or moderators presented
in Results without being mentioned in Introduction or Methods.

**Red-flag phrases:**
- "We also examined..."
- "An unexpected finding was..."
- "Further analysis revealed..."
- "Post-hoc comparisons showed..."

When these are followed by full inferential statistics (p-values,
confidence intervals) and strong claims, the work is exploratory
analysis dressed as confirmatory.

**Legitimate exploratory analysis** is clearly labelled as such
and uses appropriate language: "suggestive," "hypothesis-
generating," "warrants further investigation." The statistical
reporting is softer (effect sizes and CIs, not bare p-values),
and the Discussion frames the finding as preliminary.

**The test:** Would this analysis have been run if the primary
hypotheses had been strongly confirmed? If the answer is "no,"
it is exploratory, regardless of how it is presented.

### Check 4: Breakpoint/threshold claims without stability

The paper claims a **threshold**, satiation point, breakpoint,
or changepoint in a continuous relationship.

**Ask whether the paper reports:**
- (a) Bootstrap CI on the breakpoint location.
- (b) A formal test that the breakpoint exists (e.g., Davies
  test, permutation test).
- (c) Sensitivity to the search grid or window.

If the paper reports only the best-fit breakpoint with no
stability analysis, flag. A single optimised breakpoint in a
noisy bivariate relationship is the archetype of a HARKed
finding: the algorithm found the split, and the narrative was
written to explain it.

**Severity:** If the breakpoint is central to the paper's
contribution — the main finding, not a secondary result —
this is high-severity. The entire conclusion rests on an
unvalidated optimisation result.

Cross-reference: breakpoint claims with small n share failure
modes with Kalkomey's trap (`spurious_correlation.md`). A
breakpoint search over a continuous predictor is analogous to
testing many dichotomisations of that predictor.

### Check 5: Breakpoint survival under resampling

**Tier 2/3 — requires raw data or digitised data from the
paper's figures.**

Use `harking.check_breakpoint(x, y)` from the `harking.py`
module. This function fits segmented regression to (x, y),
bootstraps the breakpoint location, and runs a Davies
permutation test for the existence of a breakpoint.

**Returns:**
- Breakpoint location (best-fit)
- 95% bootstrap CI on breakpoint location
- Davies permutation p-value
- ΔR² (improvement over linear model)

**Interpretation:**
- If the bootstrap CI spans >50% of the search range, the
  breakpoint is **indeterminate** — the data do not constrain
  its location.
- If the Davies p > 0.05, the improvement over a linear model
  is not significant. The breakpoint does not exist in any
  statistically meaningful sense.
- If ΔR² is small (e.g., <0.05), the breakpoint adds trivial
  explanatory power even if formally significant.

This check can be applied to any bivariate threshold claim,
not only in HARKing contexts. It is essential whenever a paper
claims a "tipping point," "satiation," or "diminishing returns"
from a scatterplot.

---

## Worked example: GDP-happiness satiation claim

**Context:** Scatterplot of log GDP per capita vs. life
satisfaction for 155 countries (World Happiness dataset)
appears to plateau at high GDP. A segmented regression finds
a breakpoint at log GDP = 1.36: slope drops from 1.9 to −0.1,
ΔR² = 0.033. This looks like an Easterlin satiation finding
— above a threshold, money does not buy happiness.

### Check 4 applied (text screening)

The breakpoint is reported without stability analysis. No
bootstrap CI, no Davies test, no sensitivity to search grid.
The paper presents the best-fit breakpoint as if it were a
discovered fact.

**Flag raised:** breakpoint central to paper's claim, no
stability evidence.

### Check 5 applied (data-dependent)

```python
from bullshit_detector.harking import check_breakpoint

result = check_breakpoint(log_gdp, life_satisfaction)
# -> breakpoint: 1.36
# -> bootstrap_ci: (0.68, 1.36)  # spans most of search range
# -> davies_p: 0.45
# -> delta_r2: 0.033
```

The bootstrap CI on the breakpoint location is bimodal and
spans nearly the entire search grid. The Davies permutation
test gives p ≈ 0.45 — the ΔR² of 0.033 is well within chance
for a purely linear relationship.

**Verdict:** The breakpoint does not survive resampling. The
pattern is noise dressed as signal.

### Lesson table

| What it felt like | What it actually was |
|---|---|
| Clear satiation point | Unstable breakpoint; CI covers the whole range |
| Meaningful slope change (1.9 → −0.1) | ΔR² = 0.033, Davies p = 0.45 |
| Confirms the Easterlin paradox | HARKing template: pattern found by optimisation, narrative written to fit |

---

## Red flags summary

Quick-scan red flags for HARKing:

- All hypotheses confirmed, zero nulls (especially with 4+
  hypotheses).
- Subgroup analyses with full inferential statistics but no
  prior mention in Methods.
- A "breakpoint" or "threshold" reported without bootstrap CI
  or permutation test.
- Introduction language that mirrors Results too precisely.
- No pre-registration for a confirmatory study published
  after 2015.
- The phrase "consistent with our hypothesis" appearing for
  every single result.
- Exploratory findings reported with the same statistical
  machinery as confirmatory ones (bare p-values, strong
  directional claims).

---

## Not covered by this skill file

- **p-hacking / garden of forking paths** — overlaps with
  HARKing but is a distinct problem. p-hacking selects
  analyses; HARKing selects hypotheses. See
  `arithmetic_consistency.md` for p-value diagnostics.
- **Outcome switching** — changing primary endpoints after
  seeing data. Related but requires comparing protocol to
  publication (Goldacre et al. 2019, COMPare project). Not
  yet addressed in any skill file.
- **Publication bias / file drawer** — selective reporting of
  entire studies, not within-study hypothesis framing. Not
  addressed.
- **Registered Reports** — the structural solution to HARKing
  (peer review before data collection). This skill file
  detects HARKing; it does not evaluate whether Registered
  Reports are appropriate for a given field.
- **Time-series changepoint detection** — Check 5's
  `check_breakpoint()` handles bivariate cross-sectional
  breakpoints. Time-series structural breaks (Chow test,
  Bai-Perron) are a different statistical problem. Not yet
  addressed.

---

## References

- Kerr, N.L. (1998). "HARKing: Hypothesizing After the
  Results are Known." *Personality and Social Psychology
  Review*, 2(3), 196–217.
- Davies, R.B. (1987). "Hypothesis testing when a nuisance
  parameter is present only under the alternative."
  *Biometrika*, 74(1), 33–43.
- Goldacre, B., Drysdale, H., Dale, A., et al. (2019).
  "COMPare: a prospective cohort study correcting and
  monitoring 58 misreported trials in real time." *Trials*,
  20, 118.
- Muggeo, V.M.R. (2003). "Estimating regression models with
  unknown break-points." *Statistics in Medicine*, 22(19),
  3055–3071.
- Nosek, B.A., et al. (2018). "The preregistration
  revolution." *PNAS*, 115(11), 2600–2606.

---

## Cross-references

- `arithmetic_consistency.md` — currently lists HARKing as
  "not covered." After this file exists, update that
  cross-reference.
- `OVERVIEW.md` — add HARKing check to the decision tree.
- `spurious_correlation.md` — breakpoint claims with small n
  share failure modes with Kalkomey's trap. Cross-reference
  Check 4.
