# write-quiz run: python_fwl (2026-12-07)

Tutorial: "The FWL Theorem: Making Multivariate Regressions Intuitive".

## User decisions for this run

- **Appendix:** Section 23 (FWL with panel data) and learning objective 8 are excluded.
- **Lab:** Section 16 (the lab) is out of scope.
- **Light algebra:** 1–2 items per set on the residual-maker matrix and the lines of the proof in Section 8.2.
- **Bundle README:** the bundle had none, so one is created, with a Companions line.
- **Publishing:** one push at the end, together with python_panel_intro and the did101 revision.

## Sizing

`inspect_tutorial.py python_fwl` (with the v3.3 fix) gives:
- **Units:** 35, from 8 learning objectives, 14 thematic sections and 13 cards (7 Predict first, 1 Proof, 5 Misconception).
- **Size:** capped at 30 items per set and a 45-minute countdown.
- **Types per set:** single 19, multi 5, tf 6.

## Blueprint (in the order of the tutorial)

| # | Topic | Type | Practice | Exam |
|---|---|---|---|---|
| 1 | Confounding and the backdoor path (2, 3) | single | which variable to condition on | vitamin and age |
| 2 | Sign of the naive slope (6, 7.2) | single | predict card | richer neighborhoods redeem more |
| 3 | Reading the naive regression (6) | tf | F: significant | F: safely "no effect" |
| 4 | Units (5) | single | +0.2 = $200 | 0.35 × 5 points = $1,750 |
| 5 | The controlled regression (7.1) | multi | reading 0.2673 | interval [−0.02, 0.32] |
| 6 | OVB identity (7.2) | single | δ̂ ≈ −0.97 | naive 0.26 |
| 7 | Auxiliary regression; large samples (7.2) | single | direction | plim 0.05 |
| 8 | Sign and size of the bias (7.2) | multi | statements | training and ability |
| 9 | The FWL theorem (8.1) | single | statement | which residuals to plot |
| 10 | Equivalent estimators (8.1) | multi | three routes | crop-yield residual regression |
| 11 | Orthogonality, intercept (8.1, 8.2) | tf | F: OLS guarantees independence | T: no intercept needed |
| 12 | Residual-maker M₂ (light algebra) | single | M₂X₂ = 0 | M₂y = residuals |
| 13 | Proof lines (light algebra) | single | M₂e = e | symmetric and idempotent |
| 14 | Covariance formula and divisors (9.1) | single | 0.2673 with mixed divisors given | 0.250 |
| 15 | Matrix form (9.2) | tf | T: raw vectors | F: slope differs |
| 16 | Residualizing only the treatment (10.1) | single | predict card | why the coefficient survives |
| 17 | The missing intercept (10.2) | single | 56,466 | 5,760 |
| 18 | The Step 1 regression; SE sources (10.1–10.2) | multi | statements | the SE ladder |
| 19 | Degrees of freedom (10.3) | single | 0.118 | 0.190 |
| 20 | Which SE to report (10.3) | single | 0.1203 | 0.094 |
| 21 | Residual plot (11, 13) | single | dashed lines | a residual of −5 |
| 22 | Scaling (13) | single | slope unchanged | purpose |
| 23 | Several controls (14) | tf | T: 0.2706 both ways | T: a non-significant control can move it |
| 24 | Decomposing the shift (14; Ex. 2) | single | −0.0032 | 0.31 |
| 25 | Simpson paradox; marginal vs conditional (concept 5; 15) | single | name | hospital and severity |
| 26 | Applications (19) | multi | list | many fixed effects |
| 27 | DML (concept 7; 19.3) | single | what DML adds | why cross-fitting |
| 28 | Nonlinear confounding (18, 21) | tf | F: fixes any | F: a curve only in treatment take-up biases |
| 29 | Algebra vs identification (18, 20) | tf | T: causal only by design | T: needs no unmeasured confounder |
| 30 | Sample size (Ex. 4; 21) | single | precisely wrong | standard errors shrink tenfold |

Learning objectives 1–7 are covered in both sets; objective 4 (implementation) is tested conceptually. Objective 8 (the appendix) is out of scope.

## Fact-check

`checks/python_fwl_factcheck.py` reads `fwl_results.json` and recomputes from `data/fwl_store_data.csv`:
- the naive, full, and FWL coefficients, and the OVB identity;
- the properties of M₂ (symmetric, idempotent, M₂X₂ = 0);
- the residuals and SSR of the residual-on-residual regression;
- the Step 1 residual mean;
- overall-mean against group-mean demeaning (0.2673 against 0.2326).

**Final result: 45/45.** Two slips in the first draft were caught here, both in a distractor value: P24 (−0.0066 corrected to −0.0067) and P14 (3.7409 corrected to 3.7410).

## Reviews

### Round 1

No wrong keys.

**MUST FIX (applied):**
- **P11:** ambiguous with the normal design, so it is now worded as "OLS guarantees independence".
- **E24:** a feedback leak, and an unclear source for γ̂ and δ̂.
- **E25:** its label named the key, and the scenario copied the bedroom analogy. It is now a hospital and severity scenario.
- **Labels of E01, E12 and E22:** each hinted at the key. E12 was also ambiguous when X₂ is only a constant.

**SHOULD FIX (applied):**
- **E19:** reversed, so that its stem no longer answers E10.
- **E07:** new numbers, so that P30 no longer gives it away.
- **Feedback that answered exam items:** P12 (→ E13) and P18 (→ E10).
- **E10 options A and B:** they were answered elsewhere in the exam, so both are replaced.
- **E18 E and E26 A:** replaced.
- **E20 and E04:** they cloned their practice twins.
- **E23, E28 and E29:** they restated learn cards. E28 is now False and E29 True, which keeps the 3/3 split.
- **E14 and P14:** rebuilt around the divisor trap, which before had impossible distractors.
- **E08 B and the E09 options:** replaced.
- **Grammar and echo cues:** P09, E27 and E21.

**NICE TO HAVE (applied):**
- KaTeX instead of Unicode in P06, P07, P13, E06, E08 and E24;
- P24, P10, P17, P15, E05, E06, E15 and E30;
- the E04 label.

**Declined:** the P16/P18 and P26 A/C overlaps, which are in practice only.

### Round 2

**MUST FIX (applied):**
- **E18 E:** the round-1 replacement option was true. The Step 1 residuals do keep 0.2673 times the coupon variation that income explains. It is replaced by a false option (the residuals have mean 33.6054, not zero), with a CLAIMS check.
- **E05:** the rewording landed on the wrong key and left two near-duplicate keys. Fixed.

**SHOULD FIX (applied):**
- **E28:** the stem now assumes a constant effect, so the key cannot be argued through a variance-weighted average.
- **E10:** moved to a fresh scenario (crop yield), because P19 stated its proposition.

**NICE TO HAVE (applied):**
- E27 distractors lengthened, which brings the exam length cue into the target band;
- E26, P17 and P15 feedback.

## Validator

0 errors and 0 warnings. Two hints remain, both "key number 5 printed in E05 and E13". They are a false positive: the E17 key is 5,760.

## Browser tests

`test_quiz.py python_fwl`: **107/107 pass**.

Screenshots reviewed:
- the welcome page at 375 px;
- the math in a practice question and an exam question.

## Contradictions with the tutorial prose

None found.
