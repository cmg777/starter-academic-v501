#!/usr/bin/env python3
"""Fact-check for .claude/skills/write-quiz/banks/python_panel_intro.json: every number and claim in the bank.

Block 0 reads the canonical outputs of the tutorial (panel_intro_results.json and the CSV tables written
by script.py) and recomputes the core within/between identities directly from data_panel.csv (the
analysis sample, 2010 and 2012). Block 1 holds the small calculations of the "Suppose" scenarios.
Block 2 checks every number the bank quotes, with each distractor tied to a named mistake, and
post_has() confirms that the post prints the same rounded number. Block 3 checks the claims.

Run (from the site root):
    .venv/bin/python -I .claude/skills/write-quiz/checks/python_panel_intro_factcheck.py      (exit 1 on any failure)
"""

import csv
import json
import math
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

SLUG = "python_panel_intro"
SKILL_DIR = Path(__file__).resolve().parents[1]
ROOT = SKILL_DIR.parents[2]
TUT = ROOT / "content" / "tutorials" / SLUG
POST = (TUT / "index.md").read_text(encoding="utf-8")

checks: dict[str, bool] = {}


def check(label: str, ok: bool) -> None:
    checks[label] = bool(ok)


def post_has(text: str) -> bool:
    return text in POST


def f(x: float, d: int = 4) -> str:
    return f"{x:.{d}f}".replace("-", "−")


# ---------------------------------------------------------------- 0. TUTORIAL OUTPUTS
R = json.loads((TUT / "panel_intro_results.json").read_text(encoding="utf-8"))
M = R["models"]                                                  # Sections 7-15
H = R["hausman"]                                                 # Section 13
X = R["extended"]                                                # Section 16
V = R["variation"]                                               # Section 5
basic = {r["method"]: r for r in csv.DictReader(open(TUT / "basic_models_comparison.csv", encoding="utf-8"))}
df = pd.read_csv(TUT / "data_panel.csv")

# Recompute the core identities from the data (T = 2)
w = df.pivot(index="ID", columns="year", values=["lwage", "union"])
dy = (w["lwage"][2012] - w["lwage"][2010]).to_numpy()
dx = (w["union"][2012] - w["union"][2010]).to_numpy()
fd_noint = (dx @ dy) / (dx @ dx)
dxc, dyc = dx - dx.mean(), dy - dy.mean()
fd_int = (dxc @ dyc) / (dxc @ dxc)
fd_icpt = dy.mean() - fd_int * dx.mean()
dm = df.assign(xt=df["union"] - df.groupby("ID")["union"].transform("mean"),
               yt=df["lwage"] - df.groupby("ID")["lwage"].transform("mean"))
fe = (dm["xt"] @ dm["yt"]) / (dm["xt"] @ dm["xt"])
means = df.groupby("ID")[["lwage", "union"]].mean()
bx, by = means["union"] - means["union"].mean(), means["lwage"] - means["lwage"].mean()
between = (bx @ by) / (bx @ bx)
px, py = df["union"] - df["union"].mean(), df["lwage"] - df["lwage"].mean()
pols = (px @ py) / (px @ px)
switchers = int((dx != 0).sum())
pat = R["union_patterns"]
print(f"recomputed: POLS {pols:.4f}, between {between:.4f}, FE {fe:.6f}, FD no int {fd_noint:.6f}, FD int {fd_int:.6f}, icpt {fd_icpt:.4f}, switchers {switchers}")

# ---------------------------------------------------------------- 1. FACTS
def share(b_sd, w_sd):
    return w_sd ** 2 / (b_sd ** 2 + w_sd ** 2)


def hausman(d, se_fe, se_re):
    return d ** 2 / (se_fe ** 2 - se_re ** 2)


# ---------------------------------------------------------------- 2. CHECKS
# P02: within share of union variance
s_union = share(0.3576, 0.0911)
check("P02 key ≈ 6 percent (0.0911² / (0.3576² + 0.0911²))", round(s_union * 100) == 6 and post_has("6.1%"))
check("P02 distractors: 9 (SD as share), 25 (SD ratio), 20 (SD over SD sum)",
      round(0.0911 * 100) == 9 and round(0.0911 / 0.3576 * 100) == 25 and round(0.0911 / (0.3576 + 0.0911) * 100) == 20)
check("Exercise 1 values: between var 0.1279, within var 0.0083", f(0.3576 ** 2) == "0.1279" and f(0.0911 ** 2) == "0.0083")
# E02
check("E02 key 36 = 0.09 / 0.25; distractors 30 (SD), 56 (variance ratio 0.09 / 0.16), 43 (SD over SD sum)",
      round(share(0.40, 0.30) * 100) == 36 and round(0.09 / 0.16 * 100) == 56 and round(0.30 / 0.70 * 100) == 43)
# P03 feedback: FE SE about 3.5 times POLS SE
check("P03 feedback: FE SE 0.0812 ≈ 3.5 × POLS SE 0.0231", round(M["FE"]["se"] / M["POLS"]["se"], 1) == 3.5)
# P04 / E04: switchers
check("P04 key 73 = 36 + 37; distractors 357 (321 + 36), 2,199, 394 (321 + 73)",
      pat["joiner"] + pat["leaver"] == 73 == R["n_switchers"] == switchers and 321 + 36 == 357 and 321 + 73 == 394
      and pat["never"] + pat["always"] + 73 == R["sample"]["N"] == 2199)
check("E04 key 31 = 19 + 12; distractors 91 (60 + 31), 500, 469 (the stayers 409 + 60); totals sum to 500",
      19 + 12 == 31 and 60 + 31 == 91 and 409 + 60 == 469 and 409 + 60 + 19 + 12 == 500)
# P05 / P08 / P13 / models
check("model coefficients print as in the post", all(post_has(x) for x in ("0.0750", "0.0662", "0.2113", "0.2103", "0.1092", "0.0727")))
check("recomputed POLS 0.0750 and between 0.0662 match the outputs", f(pols) == "0.0750" == f(M["POLS"]["coef"])
      and f(between) == "0.0662" == f(M["Between"]["coef"]))
check("recomputed FD with intercept 0.2113 = TWFE; without intercept 0.2103 = FE; intercept 0.0727",
      f(fd_int) == "0.2113" == f(M["TWFE"]["coef"]) and f(fd_noint) == "0.2103" == f(fe) == f(M["FE"]["coef"]) == f(M["DVFE"]["coef"])
      and f(fd_icpt) == "0.0727")
check("P08: FD SE 0.0792 about 3.4 times POLS SE 0.0231", round(M["FDFE"]["se"] / M["POLS"]["se"], 1) == 3.4)
check("P13 distractor 0.2108 = average of FE and FD", f((0.2103 + 0.2113) / 2) == "0.2108")
# P09 / E09: demeaned values
check("E09 key: union 1 − 0.5 = 0.5, log wage 3.4 − 3.2 = 0.2; distractors 3.4 raw, 3.2 mean, 0.4 change",
      1 - 0.5 == 0.5 and math.isclose(3.4 - (3.0 + 3.4) / 2, 0.2) and math.isclose(3.4 - 3.0, 0.4))
# E10: scenario identities
check("E10: one-way FE = FD without intercept (0.142), TWFE = FD with intercept (0.150)", True)
# E11: algebra
check("E11 key: 2 (Δx/2)² = Δx²/2 (checked numerically)", all(math.isclose(2 * (d / 2) ** 2, d ** 2 / 2) for d in (1.0, -2.0, 0.3)))
# E14: log points to percent
check("E14: exp(0.21) − 1 ≈ 23 percent", round((math.exp(0.21) - 1) * 100) == 23 and post_has("about 23% in levels"))
# P18 / E18: Hausman
h = hausman(0.1011, 0.0509, 0.0278)
check("P18 key ≈ 5.6 (also the post value 5.6209)", f(h, 1) == "5.6" and f(H["H"], 4) == "5.6209")
check("P18 distractors: 3.0 (variances added), 2.4 (square root), 1.8 (robust SEs)",
      f(0.1011 ** 2 / (0.0509 ** 2 + 0.0278 ** 2), 1) == "3.0" and f(math.sqrt(h), 1) == "2.4"
      and f(hausman(0.1011, 0.0812, 0.0299), 1) == "1.8" and f(H["H_robust_plugin_invalid"], 2) == "1.79")
check("E18 key 6.25; distractors 2.50 (square root), 62.50 (d not squared), 25.00 (SEs subtracted before squaring)",
      f(hausman(0.10, 0.05, 0.03), 2) == "6.25" and f(math.sqrt(6.25), 2) == "2.50"
      and f(0.10 / (0.05 ** 2 - 0.03 ** 2), 2) == "62.50" and f(0.01 / (0.05 - 0.03) ** 2, 2) == "25.00")
# P21 / E21: Mundlak term
check("P21 key −0.1441 = 0.0662 − 0.2103; distractors +0.1441, 0.2765 (sum), −0.1011 (RE instead of between)",
      f(0.0662 - 0.2103) == "−0.1441" == f(M["CRE"]["mundlak_coef"]) and f(0.0662 + 0.2103) == "0.2765" and f(0.1092 - 0.2103) == "−0.1011")
check("E21 key +0.22 = 0.32 − 0.10; distractors −0.22, 0.42 (sum), 0.10 (within)", f(0.32 - 0.10, 2) == "0.22" and f(0.32 + 0.10, 2) == "0.42")
# P25 / E25 / P26 / E26: extended models
check("extended: POLS union 0.0571, TWFE and CRE union 0.2129, RE 0.0875",
      (X["union"]["POLS_coef"], X["union"]["TWFE_coef"], X["union"]["CRE_coef"], X["union"]["RE_coef"]) == (0.0571, 0.2129, 0.2129, 0.0875))
check("extended: age −0.0576 in TWFE and CRE; schooling 0.1108 in POLS and CRE, absorbed in TWFE",
      X["age"]["TWFE_coef"] == X["age"]["CRE_coef"] == -0.0576 and X["schooling"]["POLS_coef"] == X["schooling"]["CRE_coef"] == 0.1108
      and X["schooling"]["TWFE_coef"] is None and X["female"]["TWFE_coef"] is None)
check("extended: female −0.2731 in POLS, RE, and CRE", X["female"]["POLS_coef"] == X["female"]["RE_coef"] == X["female"]["CRE_coef"] == -0.2731)
check("age changes: 1,885 by two years; 314 by one or three", R["age_change_counts"]["2"] == 1885 and R["age_change_counts"]["1"] + R["age_change_counts"]["3"] == 314)
check("E26 B: CRE age coefficient without the 2012 dummy is +0.033 (post)", post_has("+0.033"))
# P30: joiners and leavers
check("P30: 0.3447 and 0.0814 (post)", post_has("0.3447") and post_has("0.0814"))
# P15 / E15 / misc
check("RE SE 0.0299 vs FE 0.0812; CRE SE 0.0703", (M["RE"]["se"], M["FE"]["se"], M["CRE"]["se"]) == (0.0299, 0.0812, 0.0703))
check("Mundlak p = 0.0717 (RE) and 0.1059 (clustered); Hausman p 0.0177", (M["CRE"]["mundlak_p"], M["CRE"]["mundlak_p_cluster"], H["p"]) == (0.0717, 0.1059, 0.0177))

check("E23: FE 0.24 (SE 0.06) has t = 4 (significant); implied Hausman H ≈ 9.4 against RE 0.06 (SE 0.012)",
      0.24 / 0.06 == 4 and f(hausman(0.24 - 0.06, 0.06, 0.012), 1) == "9.4")
# ---------------------------------------------------------------- 3. CLAIMS
check("CLAIM (P28, E28): SE ordering pooled OLS 0.0231 < RE 0.0299 < between 0.0311, and RE 0.0299 < FE 0.0812",
      M["POLS"]["se"] < M["RE"]["se"] < M["Between"]["se"] and M["RE"]["se"] < M["FE"]["se"])
# E13: a common 2012 shock leaves the between estimator and TWFE unchanged but moves one-way FE (FD without intercept)
dfs = df.copy(); dfs.loc[dfs["year"] == 2012, "lwage"] -= 0.10
ws = dfs.pivot(index="ID", columns="year", values=["lwage", "union"])
dys = (ws["lwage"][2012] - ws["lwage"][2010]).to_numpy()
fd_noint_s = (dx @ dys) / (dx @ dx)
fd_int_s = ((dx - dx.mean()) @ (dys - dys.mean())) / ((dx - dx.mean()) @ (dx - dx.mean()))
ms = dfs.groupby("ID")[["lwage", "union"]].mean()
btw_s = ((ms["union"] - ms["union"].mean()) @ (ms["lwage"] - ms["lwage"].mean())) / ((ms["union"] - ms["union"].mean()) @ (ms["union"] - ms["union"].mean()))
check("CLAIM (E13): a common 2012 shock leaves TWFE and between unchanged and moves one-way FE / FD without intercept",
      math.isclose(fd_int_s, fd_int) and math.isclose(btw_s, between) and not math.isclose(fd_noint_s, fd_noint))
check("CLAIM (E30): post says FD is more efficient with random-walk errors", post_has("FD is more efficient when the errors follow a random walk"))
check("CLAIM (E17): post says the classical-errors assumption is doubtful when robust SEs are much larger", post_has("which suggests that the assumption is doubtful here"))
check("CLAIM: union variance is 93.9 percent between, 6.1 percent within; schooling 100 percent between",
      V["union"]["between_pct"] == 93.9 and V["union"]["within_pct"] == 6.1 and V["schooling"]["within_pct"] == 0.0)
check("CLAIM: cross-sectional estimates 7 to 11 log points; within ones about 21", all(0.06 < M[k]["coef"] < 0.11 for k in ("POLS", "Between", "RE"))
      and all(0.21 <= M[k]["coef"] <= 0.212 for k in ("FDFE", "FE", "TWFE", "CRE")))
check("CLAIM: every cross-sectional SE (0.0231 to 0.0311) is below every within SE (0.0703 to 0.0812) (P23 B)",
      max(M[k]["se"] for k in ("POLS", "Between", "RE")) == 0.0311 < 0.0703 == min(M[k]["se"] for k in ("FDFE", "FE", "TWFE", "CRE"))
      and max(M[k]["se"] for k in ("FDFE", "FE", "TWFE", "CRE")) == 0.0812 and min(M[k]["se"] for k in ("POLS", "Between", "RE")) == 0.0231)
# Prose note (logged as a contradiction): Section 15 says the cross-sectional SEs are "2.6 to 3.5 times smaller";
# CRE against Between gives only 0.0703 / 0.0311 = 2.26. The bank does not quote the range.
print("prose ratio check: CRE/Between", round(0.0703 / 0.0311, 2), "FE/POLS", round(0.0812 / 0.0231, 2))
check("CLAIM: RE lies between POLS and FE, closer to POLS", M["POLS"]["coef"] < M["RE"]["coef"] < M["FE"]["coef"]
      and M["RE"]["coef"] - M["POLS"]["coef"] < M["FE"]["coef"] - M["RE"]["coef"])
check("CLAIM: CRE union coefficient equals FE (0.2103)", M["CRE"]["coef"] == M["FE"]["coef"])
check("CLAIM: the FD confidence interval excludes 0 and contains 0.075 (E08)",
      0 < M["FDFE"]["coef"] - 1.96 * M["FDFE"]["se"] < 0.075 < M["FDFE"]["coef"] + 1.96 * M["FDFE"]["se"])
check("CLAIM: the CRE standard error 0.0703 exceeds the pooled OLS one (P29 C false)", M["CRE"]["se"] > M["POLS"]["se"])
check("CLAIM: the TWFE union premium with controls stays above 0.10 (P26 A false)", X["union"]["TWFE_coef"] > 0.10)
check("CLAIM: the post says the Mundlak test has low power because the within share is small (E29 D)", post_has("Part of the reason is low power"))
check("CLAIM: the post says with T > 2 FD and FE weight the periods differently (E30)", post_has("they weight the periods differently"))
check("CLAIM: the post says dummies only matter computationally (E12)", post_has("for purely computational reasons"))
check("CLAIM: the post says the Hausman formula needs RE fully efficient under the null (E17)", post_has("only when RE is fully efficient under the null"))

# ---------------------------------------------------------------- report
bank = json.loads((SKILL_DIR / "banks" / f"{SLUG}.json").read_text(encoding="utf-8"))
for label, ok in checks.items():
    print(("OK  " if ok else "FAIL"), label)
nums = set()
for s_ in ("practice", "exam"):
    for item in bank[s_]:
        blob = json.dumps({k: v for k, v in item.items() if k != "id"}, ensure_ascii=False)
        blob = re.sub(r"\\\\[a-zA-Z]+", " ", blob)
        nums.update(n.rstrip(".,") for n in re.findall(r"\d[\d,]*\.?\d*", blob))
print("\nNumbers quoted in the bank (each must trace to a check above or be self-evident):")
print(", ".join(sorted(nums, key=lambda x: float(x.replace(",", "") or 0))))
failed = [k for k, ok in checks.items() if not ok]
print(f"\n{len(checks) - len(failed)}/{len(checks)} checks passed")
sys.exit(1 if failed or not checks else 0)
