# Dual-Framework Audit: Roth (2013) — "Analytics Help Unravel Complexities"

**Source:** Roth, M. (2013). "Analytics Help Unravel Complexities." *American Oil & Gas Reporter*, April 2013 Sneak Peek.  
**URL:** https://www.aogr.com/magazine/sneak-peek-preview/analytics-help-unravel-complexities  
**Supplementary material:** Presentation slides (3 images provided by user)  
**Audit date:** April 1, 2026  
**Audit framework:** Kalkomey (1997) spurious correlation screen + domain reasoning checks  
**Tools used:** `bullshit-detector==0.3.0`

---

## 1. Paper Summary

Murray Roth, president and co-founder of Transform Software and Services, presents a multivariate analytics workflow for understanding and predicting well productivity in the Eagle Ford Shale. The work uses two nested datasets:

**Full dataset (~3,500+ wells):** Public Texas Railroad Commission data covering engineering variables (horizontal length, frac stages, proppant volume, fluid volume, choke size) and regional geologic variables (depth, thickness, oil gravity). The article reports moderate correlations (e.g., proppant vs. production r ≈ 0.366) and uses nonlinear multivariate analytics — specifically ACE (Alternating Conditional Expectations), a nonlinear transform-based regression method — to model production as a function of these variables.

**Seismic-integrated subset (n=44 wells):** Within the seismic survey area (McMullen and LaSalle counties, seismic provided by Global Geophysical), 44 wells have both engineering data and extracted seismic attributes. This subset uses 5 predictors to model maximum monthly gas production:

1. **Differential stress** from seismic velocity anisotropy (best univariate predictor)
2. **Wellbore length** (engineering)
3. **Brittleness index** (proprietary; derived from λρ, μρ, and GR)
4. **Seismic amplitude @ 10 Hz** (spectral decomposition) — proxy for gas presence via attenuation
5. **Seismic amplitude @ 32 Hz** — proxy for reservoir thickness (tuning)

The presentation materials report:
- Engineering-only model: r = 0.509
- Engineering + Brittleness Index model: r = 0.623
- The predictor list and target variable (max monthly gas production) are from Roth's own presentation slide (Roth3.png)
- The r_crit = 0.297 calculation and 95% confidence intervals shown in the slides (Roth2.png) are the auditor's independent verification, not Roth's own checks

The analysis builds progressively: engineering-only → engineering + regional geology → engineering + geology + seismic. The final output is a "production sweet spot map" created by normalizing engineering parameters to constants, isolating the geological signal.

---

## 2. Source Inventory

| # | Citation | Source type | Full text in hand? | What it supports | Evidence grade | Status | Provenance |
|---|----------|------------|--------------------|------------------|----------------|--------|------------|
| 1 | Roth (2013), AOGR article | Primary | Yes (web fetch, full text) | Main analysis: methodology, n=3500 dataset, engineering/geology interplay, sweet spot mapping | Direct | Verified | Web fetch, 2026-04-01 |
| 2a | Roth presentation slide (Roth3.png) | Primary | Yes (user-provided image) | n=44 subset details: predictor list, target variable, BI formula, sweet spot map | Direct | Verified | User-uploaded image |
| 2b | Auditor's prior independent checks (ROth1.png, Roth2.png) | Primary (auditor work product) | Yes (user-provided images) | r_crit calculation, confidence intervals, crossplots with CI overlays on Roth's r values | Direct | Verified | User-uploaded images; auditor's own calculations applied to Roth's reported numbers |
| 3 | Kalkomey (1997), *The Leading Edge* | Primary | No — implemented via `bullshit-detector` package | Spurious correlation framework: r_crit, P_spurious formulas | Direct (methodological) | Package implements formulas; original paper not reviewed | [PARTIAL — FULL TEXT NOT REVIEWED; formulas verified via package documentation] |
| 4 | Barnes (2006), "Too many seismic attributes?", *CSEG Recorder* | Primary | No | Attribute redundancy framework | Contextual (domain reasoning benchmark) | [FULL TEXT NOT REVIEWED — cited for established concept] | Referenced in audit brief |
| 5 | Shmueli (2010), "To Explain or to Predict?" *Statistical Science* | Primary | No | Claim-type framework (descriptive/predictive/explanatory) | Contextual (methodological framework) | [FULL TEXT NOT REVIEWED — applied as framework only] | Referenced in system prompt |

**Notes on source limitations:**
- The AOGR article is a trade publication, not a peer-reviewed paper. It presents methodology and results but not at the level of detail expected in a journal paper (no tables of regression coefficients, no residual diagnostics, no cross-validation results).
- The presentation material (Roth3.png) provides the predictor list and target variable from Roth's own work. The statistical verification slides (ROth1.png, Roth2.png) are the auditor's independent checks — r_crit, confidence intervals, and crossplots — applied to Roth's reported r values. The r values themselves (0.509, 0.623) originate from Roth's analysis.
- Kalkomey (1997) is not reviewed in full text, but its formulas are well-established and implemented in the `bullshit-detector` package. The statistical checks here reproduce the framework, not the original paper's specific examples.

---

## 3. Statistical Audit Results

### 3a. r_crit Screen (Kalkomey Framework)

| Parameter | Value |
|-----------|-------|
| n (seismic subset) | 44 |
| α (two-tailed) | 0.05 |
| df | 42 |
| t(0.025, 42) | 2.018 |
| **r_crit** | **0.297** |

**Cross-check:** Our computed r_crit = 0.2973 matches the auditor's prior independent calculation of 0.297 (shown in Roth2.png). This `bullshit-detector` computation and the auditor's earlier manual calculation arrive at the same value, confirming internal consistency of the Kalkomey framework application.

### 3b. Reported Correlations vs. r_crit

| Model | Reported r | r_crit | Excess | Result |
|-------|-----------|--------|--------|--------|
| Engineering-only | 0.509 | 0.297 | +0.212 | **✓ PASS** |
| Engineering + BI | 0.623 | 0.297 | +0.326 | **✓ PASS** |

Both correlations clear the significance threshold by a wide margin. The engineering-only model exceeds r_crit by 71%; adding the brittleness index pushes it to 110% above r_crit.

### 3c. Confidence Intervals

| Model | r | 95% CI | CI includes zero? | Result |
|-------|---|--------|--------------------|--------|
| Engineering-only | 0.509 | [0.250, 0.700] | No | **✓ PASS** |
| Engineering + BI | 0.623 | [0.400, 0.776] | No | **✓ PASS** |

**Cross-check against auditor's prior calculations (Roth2.png):**
- Auditor's prior CI for Engineering-only = [0.250, 0.700] → `bullshit-detector` computation matches exactly.
- Auditor's prior CI for Engineering+BI = [0.400, 0.776] → `bullshit-detector` computation matches exactly.

Two independent implementations of the Fisher z-transform confidence interval yield identical results, confirming the arithmetic.

The lower bound of the Engineering+BI confidence interval (0.400) is itself above r_crit (0.297). Even the worst-case population correlation, at 95% confidence, would still be statistically significant.

### 3d. P_spurious (Multi-Attribute Spurious Correlation Probability)

| Model | r | n | k | P_spurious | Result |
|-------|---|---|---|------------|--------|
| Engineering-only | 0.509 | 44 | 5 | 0.0021 (0.21%) | **✓ PASS** |
| Engineering + BI | 0.623 | 44 | 5 | 0.00003 (0.003%) | **✓ PASS** |

With 5 predictors tested on 44 wells, the probability that either reported correlation arose by chance is negligible — 0.2% for the engineering model and 0.003% for the model with brittleness index.

**Sensitivity:** Even if Roth had tested 13 attributes (Liu-scale fishing), P_spurious at r=0.509 would only be 0.54%. The sample size of 44 provides substantial protection against spurious correlation at these effect sizes.

### 3e. Full Dataset (n ≈ 3,500)

| Parameter | Value |
|-----------|-------|
| r_crit (n=3500) | 0.033 |
| Reported proppant r | ≈ 0.366 |
| Excess over r_crit | +0.333 |
| 95% CI | [0.337, 0.394] |
| P_spurious (k=5) | ≈ 0 |

At n=3,500, the statistical bar is trivially low. Every reported correlation from the full dataset clears it by an order of magnitude. This is what a well-powered study looks like.

### 3f. Incremental Value of Brittleness Index

| Model | r | r² | Variance explained |
|-------|---|----|--------------------|
| Engineering-only | 0.509 | 0.259 | 25.9% |
| Engineering + BI | 0.623 | 0.388 | 38.8% |
| **Increment from BI** | — | **0.129** | **+12.9 percentage points** |

Adding the brittleness index produces a 50% relative improvement in explained variance over the engineering-only model. This is a substantive, not trivial, gain — and it is achieved with a single physically motivated attribute, not a shotgun of correlated seismic transforms.

### 3g. Summary Scorecard

| Check | Engineering-only | Engineering + BI |
|-------|:---:|:---:|
| r > r_crit | ✓ PASS | ✓ PASS |
| CI excludes zero | ✓ PASS | ✓ PASS |
| P_spurious < 5% | ✓ PASS (0.21%) | ✓ PASS (0.003%) |
| Slide values reproduced | ✓ MATCH | ✓ MATCH |

**All six statistical checks pass.**

---

## 4. Domain Assessment

### 4a. Are the Predictors Physically Motivated?

Each of Roth's 5 predictors maps to a distinct physical property with a defensible causal link to production:

| Predictor | Physical property measured | Why it should relate to production |
|-----------|--------------------------|-----------------------------------|
| Differential stress (from seismic velocity anisotropy) | In-situ stress state; fracture orientation and intensity | Controls hydraulic fracture propagation direction and effectiveness; higher differential stress = more aligned natural fractures = better stimulation response |
| Wellbore length | Reservoir contact area | Longer lateral = more rock exposed to drainage; direct engineering control on production |
| Brittleness index (f(λρ, μρ, GR)) | Mechanical rock properties — ratio of brittle to ductile behavior | Brittle rock fractures more effectively under hydraulic stimulation; ductile rock absorbs energy without creating conductive fractures |
| Amplitude @ 10 Hz (spectral decomposition) | Low-frequency attenuation anomaly | Low-frequency amplitude anomalies are associated with gas-saturated rock (fluid substitution effect on seismic attenuation); indicates hydrocarbon presence |
| Amplitude @ 32 Hz | Tuning thickness response | Higher-frequency amplitude responds to thin-bed tuning; maps reservoir thickness variations at the scale relevant to lateral placement |

**Verdict:** Every predictor has a clear physical mechanism linking it to production. None are arbitrary statistical fishing expeditions. The author explicitly labels the physical interpretation of each attribute on the presentation slide (e.g., "for gas presence (attenuation)" and "for reservoir thickness").

### 4b. Attribute Redundancy Check (Barnes Framework)

Barnes (2006) demonstrated that most standard seismic amplitude attributes are redundant linear or quadratic transforms of a small number of independent measurements. The key question: are Roth's seismic attributes measuring different physical properties, or are they correlated transforms of the same underlying signal?

**Assessment of Roth's attribute set:**

| Attribute pair | Independent? | Reasoning |
|----------------|:---:|-----------|
| Differential stress ↔ Amplitude @ 10 Hz | Yes | Stress anisotropy is derived from velocity differences (Vfast − Vslow); amplitude at 10 Hz is an energy/attenuation measurement. Different physical domains (velocity vs. amplitude). |
| Differential stress ↔ Amplitude @ 32 Hz | Yes | Same reasoning — velocity-derived vs. amplitude-derived. |
| Amplitude @ 10 Hz ↔ Amplitude @ 32 Hz | **Partially** | Both are amplitude measurements, but at different frequencies targeting different physical phenomena (attenuation vs. tuning). Spectral decomposition separates the broadband wavelet into frequency components that respond to different geological features. Not fully independent — both are functions of the reflected wavefield — but they carry distinct geological information (fluid content vs. bed thickness). |
| Brittleness index ↔ Differential stress | **Partially** | BI is derived from elastic moduli (λρ, μρ) and GR; differential stress is derived from velocity anisotropy. Both relate to rock mechanical properties, but they measure different aspects: BI captures static mechanical competence while differential stress captures the dynamic stress field. There is likely some correlation (stiffer rocks may sustain higher differential stress), but they are not transforms of each other. |
| Wellbore length ↔ all others | Yes | Engineering variable, independent of all geological measurements by definition. |

**Verdict:** Roth's predictor set largely avoids the Barnes redundancy trap. The two amplitude attributes (10 Hz and 32 Hz) are the closest to potential redundancy, but spectral decomposition is specifically designed to separate frequency-dependent geological effects — this is a defensible choice, not blind attribute stacking. The attribute set spans four distinct physical domains: stress state, mechanical competence, fluid content, and geometric thickness, plus the engineering control variable.

This contrasts sharply with, e.g., feeding a neural network 13 standard amplitude attributes (instantaneous amplitude, envelope, RMS amplitude, etc.) that are mostly linear/quadratic transforms of the same time-domain trace.

### 4c. Engineering vs. Geology Separation

Roth explicitly separates engineering and geological contributions. The article presents a clear progression:

1. **Engineering-only model** → r = 0.509 (25.9% variance explained)
2. **Engineering + geology** → progressively better (article describes the improvement qualitatively)
3. **Engineering + geology + seismic** → r = 0.623 with BI added (38.8% variance)

The final sweet spot map is created by *normalizing engineering to constants*, isolating what the rocks produce if all wells were drilled identically. This is methodologically sound — it explicitly decomposes the production variance into controllable (engineering) and uncontrollable (geology) components.

The article also frames the central question honestly: "leading to the question of whether well engineering or location is more important." The analysis doesn't conflate the two.

### 4d. Honesty and Limitation Acknowledgment

The article demonstrates several markers of honest reporting:

1. **Diminishing returns acknowledged:** The predictor transform plots (Figure 6, and Image 1 from presentation) show nonlinear responses with clear saturation. The text explicitly states: "The thickness of the Eagle Ford matters, to a point, beyond which hydraulic fracture effectiveness does not fully exploit reservoir thickness."

2. **Ambiguity reported, not hidden:** On proppant effects: "proppant, as visualized, has a less certain impact on production." The author does not claim a clean relationship where none exists.

3. **Regional variation stated:** "Although massive proppant deployments appear effective in the light oil regions of Karnes and Gonzales counties, more moderate and customized proppant usage appears effective in the natural gas and western regions." The author does not flatten regional heterogeneity into a single best answer.

4. **Moderate correlation reported honestly:** The proppant-production correlation of ~0.366 is described as "a moderate level of correlation" with "a large regional variation." No inflation.

5. **No overclaiming on mechanism:** The article describes patterns and predictions but does not assert that it has identified the causal mechanism of production. The language is appropriately predictive: "likely better producers," "appears to be a good threshold."

### 4e. What's Missing (Weaknesses)

No paper is perfect. Noted gaps:

1. **No cross-validation reported.** The r values are in-sample correlations. ACE is a flexible nonlinear method that can overfit, especially at n=44. The article does not mention holdout testing, k-fold cross-validation, or any out-of-sample performance metric. This is the single most important methodological gap.

2. **Proprietary brittleness index.** The BI is described as f(λρ, μρ, GR) but the functional form is proprietary. This limits reproducibility. Another researcher cannot verify whether the BI is a well-motivated elastic property combination or an optimized-to-fit composite.

3. **Trade publication, not peer-reviewed.** The AOGR article does not undergo the same review process as a journal paper. No reviewer has challenged the methodology, checked the statistics, or asked for cross-validation.

4. **ACE method description is thin.** The article describes it as "a nonlinear, multivariate analytic technique based on transforming variables into linear predictors" but does not name ACE explicitly (the acronym appears in the presentation context). Readers unfamiliar with the method cannot evaluate it from the article alone.

5. **No residual analysis.** The crossplots (Image 3) show scatter consistent with the reported r values, but no residual plots, Cook's distance, or outlier analysis is presented.

---

## 5. Claim-Type Analysis (Shmueli Framework)

| Claim in article | Claim type | Evidence provided | Match? |
|-----------------|-----------|-------------------|--------|
| "Well depth is one of the largest drivers of well production" | Descriptive | Predictor transform plots showing strong depth-production relationship across 3,500 wells | ✓ Supported — pattern demonstrated in data |
| "Wells with 5,500-foot laterals and fracture spacing of roughly 300 feet... are likely better producers" | Predictive | ACE model output; nonlinear transform analysis | ✓ Supported — predictive claim from fitted model, appropriately hedged with "likely" |
| "Treatment levels above 5 million pounds" show no clear additional benefit | Descriptive | Predictor transform plots showing proppant saturation | ✓ Supported — pattern visible in data; appropriately qualified ("no clear statistical indication") |
| Sweet spot map shows "what the rocks likely would produce if every well was drilled and completed the same way" | Predictive | Engineering-normalized model output | ✓ Supported — predictive use of a fitted model with appropriate conditional language |
| "A reliable and explainable nonlinear prediction model" | Descriptive (self-characterization) | In-sample r values, CIs | **Partially supported** — "reliable" implies out-of-sample performance, but no cross-validation is presented. The model is explainable (predictor transforms are shown and interpreted), but reliability in the predictive sense is asserted, not demonstrated. |

**Overall claim-type assessment:** Roth's language is carefully calibrated to the evidence type. He describes patterns as patterns, frames predictions as conditional ("likely," "appears to be"), and does not make causal/explanatory claims that the data cannot support. The one stretch is the word "reliable," which implies generalization without cross-validation evidence.

---

## 6. Overall Verdict

### Does Roth (2013) pass the dual-framework audit?

**Statistical framework (Kalkomey): YES — all checks pass.**

- Both reported correlations (r=0.509, r=0.623) clear r_crit (0.297) by wide margins.
- Both 95% confidence intervals exclude zero.
- P_spurious is negligible (0.21% and 0.003%) with k=5 predictors.
- These checks were applied independently to Roth's reported numbers; the paper's results survive external statistical audit.

**Domain reasoning framework: YES — with minor caveats.**

- Predictors are physically motivated and non-redundant.
- Engineering and geology are explicitly separated.
- Limitations and ambiguity are reported honestly.
- Language matches the evidence type (descriptive/predictive, not explanatory).
- **Caveats:** No cross-validation, proprietary BI, trade publication format.

### Where is it strong?

1. **Sample size.** n=44 for the seismic subset and n=3,500 for the full dataset provide genuine statistical power. At these sample sizes, the Kalkomey framework protects against spurious correlation.
2. **Predictor discipline.** Five predictors spanning distinct physical domains, not 13 redundant transforms of the same trace.
3. **Honest reporting.** Diminishing returns, regional variation, and uncertain proppant effects are reported without inflation.
4. **Survives independent audit.** The Kalkomey checks were applied externally to Roth's reported numbers, and every metric passes comfortably. The paper did not need to self-audit — its design choices (sample size, predictor count, physical motivation) made it robust to scrutiny.
5. **Progressive model building.** Engineering → engineering+geology → engineering+geology+seismic, showing what each layer adds.

### Where could it be stronger?

1. **Cross-validation.** The most important missing element. ACE can overfit, especially at n=44 with nonlinear transforms. A leave-one-out or k-fold CV would substantially strengthen the "reliable" claim.
2. **Reproducibility.** Proprietary BI limits external verification.
3. **Publication venue.** Peer review would have caught (1) and demanded (2).

### Context for the paired blog post

Roth (2013) demonstrates what honest multivariate geoscience looks like in a well-powered setting. The Eagle Ford's 3,500+ wells provided the data density to support multivariate statistics. The seismic subset at n=44 is smaller but still comfortably above the Kalkomey danger zone — and when the Kalkomey checks are applied independently, everything passes.

The contrast with Liu et al. (2023) is not about one author being smarter or more honest. It's about matching methodology to available data. Roth had the wells. The Eagle Ford is one of the most heavily drilled plays on earth. Not every geoscience problem comes with 3,500 calibration points — and when you only have 6 wells, 13 attributes is a recipe for guaranteed spurious correlation (P_spurious ≈ 49% even at r_crit).

The lesson: the statistical checks don't care about your intentions. They care about your sample size, your number of predictors, and your effect size. Roth's numbers pass. The framework is the same framework either way.
