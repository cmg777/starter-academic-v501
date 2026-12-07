# Introduction to Difference-in-Differences (DiD) in Python

**Status:** Script executed successfully
**Language:** Python
**Last run:** 2026-12-01

## Overview

Beginner-friendly tutorial on difference-in-differences with PyFixest. A simulated after-school tutoring program reaches 10 of 35 high schools (Corral and Yang, 2024). The post contrasts the naive before-after change (36.20 GPA points) with the DiD estimate (ATT 25.32), estimates it manually, with OLS and with two-way fixed effects, compares iid, HC1, CRV1, and CRV3 standard errors, builds tables with etable() and Great Tables, and estimates an eight-period event study.

## Pipeline Progress

- [x] Script (`script.py`), with its printed output in `execution_log.txt`
- [x] Blog post (`index.md`), with notebook (`notebook.ipynb`) and Quarto bundle (`python_did101.zip`, built by `build_bundle.sh`)
- [x] Infographic brief (`infographic_instructions.md`)
- [x] Slides (`slides/`) and interactive AhaSlides deck (`ahaslides/`)
- [x] Web app (`web_app/`)
- [x] Data dictionary (`data/`, built by `data/build_data_dictionary.py`)
- [x] Cheat sheets (`cheatsheet_python.py`, `cheatsheet_R.R`, `cheatsheet_stata.do`) and a Stata do-file (`analysis.do`)

## Generated Figures

| # | File | Description |
|---|------|-------------|
| 1 | `did101_panelview.png` | Treatment assignment across 35 schools and 2 periods |
| 2 | `did101_its.png` | Naive before-after comparison of the treated schools |
| 3 | `did101_counterfactual.png` | Treated, comparison, and counterfactual paths |
| 4 | `did101_diff_plot.png` | The manual 2×2 calculation |
| 5 | `did101_se_comparison.png` | Standard errors under iid, HC1, CRV1, and CRV3 |
| 6 | `did101_table2.png`, `did101_table2.tex` | Regression table across three specifications |
| 7 | `did101_coefplot.png` | The DiD coefficient across specifications |
| 8 | `did101_panelview_event.png` | Treatment assignment for the eight-period event study |
| 9 | `did101_event_study.png`, `did101_event_table.png` | Event-study coefficients |

## Datasets

| File | Rows | Cols | Description |
|------|------|------|-------------|
| `data/tutoring_did.csv` | 70 | 7 | 2×2 panel: 35 schools, 2 periods |
| `data/tutoring_didevent.csv` | 280 | 8 | Event-study panel: 35 schools, 8 periods |

## Companions

- **Quiz** (`quiz/index.html`): Practice and Exam self-assessment, built by the `write-quiz` skill from `.claude/skills/write-quiz/banks/python_did101.json`.
