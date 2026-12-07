# write-quiz run: python_panel_intro (2026-12-07)

Tutorial: "Introduction to Panel Data Methods in Python".

## User decisions for this run

- **Labs:** out of scope (Section 17, and learning objective 7, which consists of the lab experiments).
- **Light algebra:** 1–2 items per set on the algebra itself, here the T = 2 proof of Section 10 and the Mundlak proof of Section 14.
- **Publishing:** one push at the end, together with python_fwl and the did101 revision.

## Sizing

The inspector is fixed in this run: it now reads numbered objective lists and skips "Key concepts at a glance". `inspect_tutorial.py python_panel_intro` then gives:
- **Units:** 35, from 7 learning objectives, 14 thematic sections and 14 cards (7 Predict first, 2 Proof, 5 Misconception).
- **Size:** capped at 30 items per set, a 45-minute countdown, and a pass mark of 80%.
- **Types per set:** single 19, multi 5, tf 6.
- **Difficulty per set:** recall 4, understanding 10, application 16.

## Blueprint (in the order of the tutorial)

| # | Topic | Type | Practice | Exam |
|---|---|---|---|---|
| 1 | Why panel data (1.1) | single | what a within comparison removes | union nurses scenario |
| 2 | Between and within variance (5) | single | union share 6 percent | SDs 0.40 and 0.30 → 36 percent |
| 3 | Within variation and precision (5, 9) | tf | T: FE less precise | T: more switchers, smaller SE |
| 4 | Who identifies FE (6; Ex. 2) | single | 73 switchers | exporting firms, 31 |
| 5 | Pooled OLS (7) | multi | reading 0.0750 | training scenario |
| 6 | Between estimator (8) | single | definition | why close to pooled OLS |
| 7 | First differences (9) | single | why α cancels | which trait is removed |
| 8 | Reading the FD estimate (9) | single | predict card | the interval [0.06, 0.37] |
| 9 | Within transformation (concept 3; 10) | single | always-member → 0, 0 | joiner, union 0.5 and log wage 0.2 |
| 10 | FD = FE at T = 2 (10–11) | single | the intercept | one-way 0.142, two-way 0.150 |
| 11 | T = 2 proof (light algebra) | single | x̃ = Δx/2 | x̃₁² + x̃₂² = Δx²/2 |
| 12 | Dummy-variable FE (10) | tf | T: same coefficient | F: different with 100,000 workers |
| 13 | TWFE and common shocks (11) | single | TWFE = 0.2113 | a 2012 recession |
| 14 | Time-invariant regressors; log points (5, 11; concept 5) | tf | F: schooling from switchers | T: 0.21 ≈ 23 percent |
| 15 | Random effects (12) | single | the assumption | why close to pooled OLS |
| 16 | Consistency and efficiency (12) | multi | statements | ability scenario |
| 17 | Hausman test (13) | single | the null | robust ≫ classical SEs |
| 18 | Hausman computation (13) | single | ≈ 5.6 | 6.25 |
| 19 | Robust Hausman, reading tests (13, 18) | tf | F: plug-in is valid | F: p = 0.40 proves no correlation |
| 20 | CRE (14) | single | predict card: 0.2103 | CRE 0.35 → FE 0.35 |
| 21 | Mundlak term (14) | single | −0.1441 | +0.22 |
| 22 | Mundlak proof (light algebra) | single | orthogonality | the residual of x on [1, x̄] |
| 23 | Method comparison (15) | multi | two groups | training study |
| 24 | Selection (15, 19) | single | negative selection | positive selection |
| 25 | Age in TWFE (16) | single | sign flip −0.0576 | identical aging is absorbed |
| 26 | Extended models (16) | multi | statements | gap survives the controls |
| 27 | What FE removes (18, 19) | tf | F: all confounding | F: firm reorganization |
| 28 | Precision vs credibility (12, 18) | tf | T: RE precise, less credible | T: precise yet inconsistent |
| 29 | Discussion (19) | multi | why lead with CRE | the two specification tests |
| 30 | Exercises and T > 2 (Ex. 5; 20) | single | joiners vs leavers | random walk → first differences |

**Learning objectives:**
- objectives 1–6 are covered in each set;
- objective 2 (implement in pyfixest and linearmodels) is tested conceptually;
- objective 7 is out of scope, with the lab.

## Fact-check

`checks/python_panel_intro_factcheck.py` reads `panel_intro_results.json` and the CSVs.
- It recomputes pooled OLS, between, FE, and FD with and without an intercept directly from `data_panel.csv`.
- It also checks, on that data, that a common 2012 shock leaves TWFE and the between estimator unchanged but moves one-way FE (E13).
- **Final result: 46/46.**

## Reviews

### Round 1

No wrong keys, except that E13 had two defensible answers.

**MUST FIX (applied):**
- **E13:** a common 2012 shock is also removed by the between estimator, so B is now first differences without an intercept and D is random effects. The label is neutral, and the feedback is now one neutral line.
- **E23:** rewritten (FE 0.24, SE 0.06). The old version had a key open to attack and an option that answered E20.
- **E27:** the label is neutral.

**SHOULD FIX (applied):**
- **Cross-item giveaways:** E11 → E09, E05 B → E24, E26 → E20, and E16 C.
- **Exam items that restated learn cards:** E17, E30 and E28 are rewritten as applications.
- **Hedge and length cues:** E03, E27, E07, E08, E15 and E25.
- **Grammar and number cues:** P22, where only the key did not start with "Because", and P08, where only the key held numbers.
- **Practice feedback that stated exam answers:** P22, P24, P09, P25 and P12.
- **Distractor roles shared with practice twins:** E02 (56 percent), E18 (62.50) and E04 (469).

**NICE TO HAVE (applied):** P15, P17 and P23 reworded, P01 C replaced, and a fifth option added to E29.

**Declined:** E06 and E15 share a rationale, but they ask about different estimators, so both are kept. E22 is kept as the requested light-algebra item.

### Round 2

**MUST FIX (applied):** P28 and E28 wrongly said that random effects has the smallest standard error. Pooled OLS has the smallest, 0.0231. Both items now compare RE only with FE (0.0299 against 0.0812), and a CLAIMS check now verifies this ordering.

**SHOULD FIX (applied):**
- E29 E is replaced, because E17 answered the old option.
- P12 is True again and P14 is now False, so that P12 and E12 no longer test the same proposition with the same answer.
- E30 B and C no longer use absolutes.

**NICE TO HAVE (applied):** E23 D is replaced.

## Validator

0 errors, 0 warnings, 0 hints.

## Browser tests

`test_quiz.py python_panel_intro`: **107/107 pass**.

Screenshots reviewed:
- the math in a practice question;
- an exam question at 375 px;
- the certificate.

## Contradictions with the tutorial prose

- **index.md line 835 (Section 15):** the prose says the cross-sectional standard errors are "2.6 to 3.5 times smaller". This holds against FE and FDFE, but not against CRE: 0.0703 / 0.0311 = 2.26. The bank does not quote the range. **Fixed later on 2026-12-07:** the range now reads "2.3 to 3.5 times smaller" (0.0703 / 0.0311 = 2.26 to 0.0812 / 0.0231 = 3.52) in `index.md`, `notebook.ipynb`, `references/tutorial.qmd` (zip rebuilt) and the AhaSlides sources, and in the presenter note of the live AhaSlides slide 161235772.

## Next steps

- If the quiz size changes, update the call-to-action paragraph of the post, which states 30 questions and 45 minutes.
