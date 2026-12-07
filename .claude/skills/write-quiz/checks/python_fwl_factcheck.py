#!/usr/bin/env python3
"""Fact-check for .claude/skills/write-quiz/banks/python_fwl.json: every number and claim in the bank.

Block 0 reads the canonical outputs of the tutorial (fwl_results.json, written by script.py) and
recomputes the FWL and OVB quantities directly from data/fwl_store_data.csv with NumPy (the January
sample of 50 restaurants). Block 1 holds the small calculations of the "Suppose" scenarios. Block 2
checks every number the bank quotes, with each distractor tied to a named mistake, and post_has()
confirms that the post prints the same rounded number. Block 3 checks the claims. The appendix
(Section 23) is out of scope by user decision.

Run (from the site root):
    .venv/bin/python -I .claude/skills/write-quiz/checks/python_fwl_factcheck.py      (exit 1 on any failure)
"""

import json
import math
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

SLUG = "python_fwl"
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
R = json.loads((TUT / "fwl_results.json").read_text(encoding="utf-8"))
MOD = {m["method"]: m for m in R["models"]}
naive, full = MOD["Naive OLS (no controls)"], MOD["Full OLS (+ income)"]
step1, step1i, step2 = MOD["FWL Step 1 (residualize X only)"], MOD["FWL Step 1 + intercept"], MOD["FWL Step 2 (residualize both)"]
full2, fwl2, scaled = MOD["Full OLS (+ income + day)"], MOD["FWL (+ income + day)"], MOD["Scaled residuals"]
OVB, LAD, DOW = R["ovb"], R["se_ladder"], R["extra"]["dayofweek_decomposition"]
df = pd.read_csv(TUT / "data" / "fwl_store_data.csv")
n = len(df)


def ols(y, X):
    X = np.column_stack(X)
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    return b, y - X @ b


one = np.ones(n)
y, x1, x2 = df["sales"].to_numpy(float), df["coupons"].to_numpy(float), df["income"].to_numpy(float)
b_full, e_full = ols(y, [one, x1, x2])
b_naive, _ = ols(y, [one, x1])
_, x1t = ols(x1, [one, x2])
_, yt = ols(y, [one, x2])
b_fwl = (x1t @ yt) / (x1t @ x1t)
X2 = np.column_stack([one, x2])
M2 = np.eye(n) - X2 @ np.linalg.inv(X2.T @ X2) @ X2.T
delta = np.polyfit(x1, x2, 1)[0]
print(f"recomputed: naive {b_naive[1]:.4f}, full {b_full[1]:.4f}, FWL {b_fwl:.4f}, gamma {b_full[2]:.4f}, delta {delta:.4f}")

# ---------------------------------------------------------------- 2. CHECKS
check("n = 50 restaurants; mean sales 33.61, mean redemption 33.84", n == 50 and f(R["describe"]["sales"]["mean"], 2) == "33.61" and post_has("33.84%"))
check("recomputed naive −0.1059, full 0.2673, FWL 0.2673, gamma 0.3836, delta −0.9730 match the outputs",
      f(b_naive[1]) == f(naive["coef"]) == "−0.1059" and f(b_full[1]) == f(b_fwl) == f(full["coef"]) == "0.2673"
      and f(b_full[2]) == f(OVB["gamma_hat"]) == "0.3836" and f(delta) == f(OVB["delta_hat_income_on_coupons"]) == "−0.9730")
check("P03 / E03: naive p = 0.365, CI [−0.339, 0.127]", f(naive["p"], 3) == "0.365" and f(naive["ci_lo"], 3) == "−0.339" and f(naive["ci_hi"], 3) == "0.127")
check("P04: 0.2 thousand dollars = $200; distractors $0.20, $2,000", math.isclose(0.2 * 1000, 200) and post_has("\\\\$200"))
check("P05: full coupon 0.2673, SE 0.120, p 0.031, CI [0.025, 0.509]; income 0.3836",
      f(full["se"], 3) == "0.120" and f(full["p"], 3) == "0.031" and f(full["ci_lo"], 3) == "0.025" and f(full["ci_hi"], 3) == "0.509"
      and full["ci_lo"] < 0.2 < full["ci_hi"] and R["full_income_p"] < 0.001)
check("E05: 0.2 in [−0.02, 0.32] and 0 in the interval", -0.02 < 0.2 < 0.32 and -0.02 < 0 < 0.32)
gap = naive["coef"] - full["coef"]
check("P06 key δ̂ ≈ −0.97 = −0.3732 / 0.3836; distractors −0.37 (gap), −1.03 (γ̂ / gap), +0.97",
      f(gap) == "−0.3732" and f(-0.3732 / 0.3836, 2) == "−0.97" and f(0.3836 / -0.3732, 2) == "−1.03")
check("OVB identity exact: γ̂ δ̂ = naive − full", math.isclose(OVB["product"], OVB["naive_minus_full"], abs_tol=1e-12)
      and math.isclose(b_full[2] * delta, b_naive[1] - b_full[1], abs_tol=1e-10))
check("P07: wrong direction (coupons on income) slope −0.3935", f(OVB["wrong_direction_coupons_on_income"]) == "−0.3935")
check("E06 key 0.26 = 0.50 + 0.40 × (−0.60); distractors 0.74 (sign), −0.24 (bias only), 0.50 (full)",
      f(0.50 + 0.40 * -0.60, 2) == "0.26" and f(0.50 - 0.40 * -0.60, 2) == "0.74" and f(0.40 * -0.60, 2) == "−0.24")
check("P16: Step 1 SE 1.2715, p 0.834", f(step1["se"]) == "1.2715" and f(step1["p"], 3) == "0.834")
check("P17 key ≈ 56,466 = 50 × 33.6054²; distractors 1,129 (mean²), 1,680 (n × mean), 57,181 (whole SSR)",
      round(50 * 33.6054 ** 2) == 56466 and round(33.6054 ** 2) == 1129 and round(50 * 33.6054) == 1680 and post_has("57,181")
      and post_has("56,466"))
check("E17 key 5,760 = 40 × 12²; distractors 480, 144, 230,400 (n² × mean²)", 40 * 144 == 5760 and 40 * 12 == 480 and 1600 * 144 == 230400)
check("E18: SE ladder 1.2715, 0.1437, 0.1422, 0.1203; share closed ≈ 0.98",
      [f(LAD[k]) for k in ("step1_no_intercept", "step1_with_intercept", "step1_demeaned_sales", "full_model")] == ["1.2715", "0.1437", "0.1422", "0.1203"]
      and f(R["se_ladder_share_closed_by_intercept_levels"], 2) == "0.98" and post_has("715.0") and post_has("491"))
check("P19 key ≈ 0.118 = 0.1203 × √(47/49); distractors 0.120, 0.123 (× √(49/47)), 0.115 (× 47/49)",
      f(0.1203 * math.sqrt(47 / 49), 3) == "0.118" == f(LAD["step2_residualize_both"], 3) and f(0.1203 * math.sqrt(49 / 47), 3) == "0.123"
      and f(0.1203 * 47 / 49, 3) == "0.115" and f(R["sqrt_47_over_49"]) == "0.9794")
check("P20: Step 2 SE 0.1178", f(step2["se"]) == "0.1178")
check("P23 / E23: two controls 0.2706 both ways", f(full2["coef"]) == f(fwl2["coef"]) == "0.2706")
check("P24 key ≈ −0.0032 = 0.3195 × (−0.0101); distractors −0.0243 (raw corr), −0.0067 (partial corr), +0.3094 (sum)",
      f(0.3195 * -0.0101) == "−0.0032" and f(DOW["shift"]) == "−0.0032" and f(DOW["gamma_dow"]) == "0.3195"
      and f(DOW["delta_dow_partial"]) == "−0.0101" and f(0.3195 * -0.076) == "−0.0243" and f(0.3195 * -0.021) == "−0.0067"
      and f(0.3195 - 0.0101) == "0.3094" and post_has("−0.076") and post_has("−0.021"))
check("E24 key 0.31: 0.30 = b + 0.5 × (−0.02); distractors 0.29 (sign), 0.30 (no change), 0.80 (added γ̂)",
      math.isclose(0.30 - 0.5 * -0.02, 0.31) and math.isclose(0.30 + 0.5 * -0.02, 0.29))
check("P30: n = 50,000 naive −0.0973 (SE 0.0024), FWL 0.1999 (SE 0.0028)", post_has("−0.0973") and post_has("+0.1999 (SE 0.0028)"))
check("E30 key ≈ 10 = √(50,000 / 500); distractors 100, 3.2 (√10), 1", round(math.sqrt(50000 / 500)) == 10 and f(math.sqrt(10), 1) == "3.2")
check("P13: scaled regression slope 0.2673, SE 0.119 with 48 df", f(scaled["coef"]) == "0.2673" and f(scaled["se"], 3) == "0.119" and scaled["df_resid"] == 48)

check("E04 key ≈ $1,750 = 0.35 × 5 thousand; distractors $350 (one point), $1.75 (thousands dropped), 1.75 percent",
      math.isclose(0.35 * 5 * 1000, 1750) and math.isclose(0.35 * 1000, 350))
check("E07 key 0.05 = 0.3 + 0.5 × (−30 / 60); distractors 0.30 (no bias), 0.55 (bias subtracted), −0.25 (bias only)",
      f(0.3 + 0.5 * (-30 / 60), 2) == "0.05" and f(0.3 - 0.5 * (-0.5), 2) == "0.55" and f(0.5 * -0.5, 2) == "−0.25")
check("P14 key 0.2673 = 3.9380 / (14.4374 × 50/49); distractors 0.2728 (mixed), 3.6662 (inverted), 0.2783 (wrong-way correction)",
      f(14.7320 * 49 / 50) == "14.4374" and f(3.9380 / (14.4374 * 50 / 49)) == "0.2673" and f(3.9380 / 14.4374) == "0.2728"
      and f(14.4374 / 3.9380) == "3.6662" and f(3.9380 / (14.4374 * 49 / 50)) == "0.2783")
check("E14 key 0.250 = 2.0 × 41/40 / 8.2; distractors 0.244 (mixed), 4.100 (inverted), 0.238 (wrong-way correction)",
      f(2.0 * 41 / 40 / 8.2, 3) == "0.250" and f(2.0 / 8.2, 3) == "0.244" and f(8.2 / 2.0, 3) == "4.100" and f(2.0 * 40 / 41 / 8.2, 3) == "0.238")
check("E19 key ≈ 0.190 = 0.18 × √(29/26); distractors 0.180, 0.201 (no square root), 0.170 (wrong direction)",
      f(0.18 * math.sqrt(29 / 26), 3) == "0.190" and f(0.18 * 29 / 26, 3) == "0.201" and f(0.18 * math.sqrt(26 / 29), 3) == "0.170")
check("E23 explanation: day of week 0.3195 with p = 0.198; coupon 0.2673 → 0.2706", f(R["full2_dayofweek_coef"]) == "0.3195" and f(R["full2_dayofweek_p"], 3) == "0.198")

# ---------------------------------------------------------------- 3. CLAIMS
check("CLAIM: residualized coupons are uncorrelated with income and have mean zero", abs(np.corrcoef(x1t, x2)[0, 1]) < 1e-10 and abs(x1t.mean()) < 1e-10)
check("CLAIM: M2 is symmetric and idempotent, and M2 X2 = 0", np.allclose(M2, M2.T) and np.allclose(M2 @ M2, M2) and np.allclose(M2 @ X2, 0))
check("CLAIM: M2 y returns the residuals of y on X2", np.allclose(M2 @ y, yt))
check("CLAIM: regressing M2 y on M2 x1 returns the full coefficient (E15 false)", math.isclose((M2 @ x1) @ (M2 @ y) / ((M2 @ x1) @ (M2 @ x1)), b_full[1]))
check("CLAIM: the residual-on-residual regression leaves the full-model residuals (E10)", np.allclose(yt - b_fwl * x1t, e_full))
check("CLAIM: raw sales on residualized coupons (no intercept) gives the full coefficient (P18 C, E16)", math.isclose((x1t @ y) / (x1t @ x1t), b_full[1]))
check("CLAIM: residualized y on raw x1 does NOT give the full coefficient (P10 C false)", not math.isclose((x1 @ yt) / (x1 @ x1), b_full[1], rel_tol=1e-3))
check("CLAIM: every coefficient in the Step ladder is 0.2673", all(f(m["coef"]) == "0.2673" for m in (step1, step1i, step2, scaled)))
check("CLAIM: the day of week is independent of coupons in the design (the DGP has no such arrow)", R["dgp"]["sales_on_dayofweek"] == 0.5
      and "dayofweek" not in json.dumps({k: v for k, v in R["dgp"].items() if k.startswith("coupons")}))
check("CLAIM: post says the residualized SE overstates precision because software ignores estimated parameters (P20, E20)", post_has("slightly overstates precision"))
check("CLAIM: post says cross-fitting keeps a learner from fitting its own noise (E27)", post_has("cannot fit a restaurant's own noise"))
check("CLAIM: post says FWL is algebra, not identification (P29, E29)", post_has("FWL is algebra, not identification"))
check("CLAIM: post gives the nonlinear outcome case as the failure (E28)", post_has("Bias arises when the *outcome* equation has a nonlinear term"))
check("CLAIM: post explains the −5 residual reading (E21)", post_has("5 percentage points (5 of the 100 coupons) below what income alone would predict"))

dow = df["dayofweek"].to_numpy(float)
# E26 A (false): subtracting the overall means (one intercept) is not the same as subtracting group means (group dummies)
grp = df.groupby("dayofweek")[["sales", "coupons", "income"]].transform("mean")
dm = df[["sales", "coupons", "income"]] - grp
b_within, _ = ols(dm["sales"].to_numpy(float), [dm["coupons"].to_numpy(float), dm["income"].to_numpy(float)])
om = df[["sales", "coupons", "income"]] - df[["sales", "coupons", "income"]].mean()
b_overall, _ = ols(om["sales"].to_numpy(float), [om["coupons"].to_numpy(float), om["income"].to_numpy(float)])
check("CLAIM (E26 A false): overall-mean demeaning gives 0.2673, group-mean demeaning gives 0.2326 (Exercise 6)",
      f(b_overall[0]) == "0.2673" and f(b_within[0]) == "0.2326")
check("CLAIM (E28 false): a curve in the treatment equation alone leaves the linear control unbiased (Exercise 7a)", post_has("0.200 when only coupons curve in income"))

res1 = y - ((x1t @ y) / (x1t @ x1t)) * x1t      # Step 1 residuals (raw sales on residualized coupons, no intercept)
check("CLAIM (E18 E false): the Step 1 residuals have mean 33.6054, not zero", f(res1.mean()) == "33.6054")

# ---------------------------------------------------------------- report
bank = json.loads((SKILL_DIR / "banks" / f"{SLUG}.json").read_text(encoding="utf-8"))
for label, ok in checks.items():
    print(("OK  " if ok else "FAIL"), label)
nums = set()
for s_ in ("practice", "exam"):
    for item in bank[s_]:
        blob = json.dumps({k: v for k, v in item.items() if k != "id"}, ensure_ascii=False)
        blob = re.sub(r"\\\\[a-zA-Z]+", " ", blob)
        nums.update(n_.rstrip(".,") for n_ in re.findall(r"\d[\d,]*\.?\d*", blob))
print("\nNumbers quoted in the bank (each must trace to a check above or be self-evident):")
print(", ".join(sorted(nums, key=lambda x: float(x.replace(",", "") or 0))))
failed = [k for k, ok in checks.items() if not ok]
print(f"\n{len(checks) - len(failed)}/{len(checks)} checks passed")
sys.exit(1 if failed or not checks else 0)
