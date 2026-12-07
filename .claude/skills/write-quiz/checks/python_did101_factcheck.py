#!/usr/bin/env python3
"""Fact-check for .claude/skills/write-quiz/banks/python_did101.json: every number and claim in the bank.

Block 0 reads the canonical data of the tutorial (data/tutoring_did.csv and data/tutoring_didevent.csv,
the files that script.py analyzes) and re-estimates every model with PyFixest, as the tutorial does; it
never copies a number from the prose. Block 1 holds the small calculations of the "Suppose" scenarios.
Block 2 checks every number the bank quotes (keys and distractors, each distractor tied to a named
mistake), and post_has() confirms that the post prints the same rounded number where the bank attributes
it to the tutorial. Block 3 checks the claims the items rely on.

Run (from the site root):
    .venv/bin/python -I .claude/skills/write-quiz/checks/python_did101_factcheck.py      (exit 1 on any failure)
"""

import json
import math
import re
import sys
import warnings
from pathlib import Path

import pandas as pd
import pyfixest as pf
from scipy import stats

warnings.filterwarnings("ignore")

SLUG = "python_did101"
SKILL_DIR = Path(__file__).resolve().parents[1]
ROOT = SKILL_DIR.parents[2]
TUT = ROOT / "content" / "tutorials" / SLUG
POST = (TUT / "index.md").read_text(encoding="utf-8")

checks: dict[str, bool] = {}


def check(label: str, ok: bool) -> None:
    checks[label] = bool(ok)


def close(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol * max(1.0, abs(b))


def post_has(text: str) -> bool:
    """The post prints this exact string (numbers with the minus sign − as the post writes them)."""
    return text in POST


def f(x: float, d: int = 2) -> str:
    """Rounded, with the minus sign of the post."""
    return f"{x:.{d}f}".replace("-", "−")


# ---------------------------------------------------------------- 0. TUTORIAL OUTPUTS (re-estimated)
df = pd.read_csv(TUT / "data" / "tutoring_did.csv").astype(float)        # Section 3 (70 x 7)
ev = pd.read_csv(TUT / "data" / "tutoring_didevent.csv").astype(float)   # Section 11.1 (280 rows)

means = df.groupby(["treated", "post"])["gpa"].mean()                    # Section 5
cp, cq, tp, tq = means[(0, 0)], means[(0, 1)], means[(1, 0)], means[(1, 1)]
ols = pf.feols("gpa ~ treated + post + txp", data=df, vcov="HC1")        # Section 7.1
b = ols.coef()
twfe = {name: pf.feols("gpa ~ txp | id + time", data=df, vcov=vc)        # Sections 7.2 and 8
        for name, vc in (("iid", "iid"), ("HC1", "HC1"), ("CRV1", {"CRV1": "id"}), ("CRV3", {"CRV3": "id"}))}
cov = pf.feols("gpa ~ txp + female_share | id + time", data=df, vcov={"CRV1": "id"})   # Section 7.3
wide = df.pivot(index="id", columns="time", values="gpa")                # Exercise 1
wide["dgpa"] = wide[2.0] - wide[1.0]
wide["treated"] = df.groupby("id")["treated"].first()
fd = pf.feols("dgpa ~ treated", data=wide.reset_index(), vcov="HC1")
ev["ttt"] = ev["timeToTreat"].fillna(-99)
es = pf.feols("gpa ~ i(ttt, ref=-1.0) | id + time", data=ev, vcov={"CRV1": "id"})       # Section 11.3
esc = {float(re.search(r"::(-?\d+\.\d)", k).group(1)): v for k, v in es.coef().items()}
esp = {float(re.search(r"::(-?\d+\.\d)", k).group(1)): v for k, v in es.pvalue().items()}
pre = ev[ev["post"] == 0].copy()                                         # Exercise 3
pre["fake_txp"] = pre["treated"] * (pre["time"] >= 3).astype(float)
plac = pf.feols("gpa ~ fake_txp | id + time", data=pre, vcov={"CRV1": "id"})

# ---------------------------------------------------------------- 1. FACTS
naive = tq - tp
trend = cq - cp
did = naive - trend
r = {k: round(v, 2) for k, v in dict(cp=cp, cq=cq, tp=tp, tq=tq).items()}
naive_r, trend_r = round(r["tq"] - r["tp"], 2), round(r["cq"] - r["cp"], 2)
did_r = round(naive_r - trend_r, 2)
se = {k: m.se()["txp"] for k, m in twfe.items()}
tstat = {k: m.tstat()["txp"] for k, m in twfe.items()}
G = df["id"].nunique()
tcrit = stats.t.ppf(0.975, df=G - 1)
print(f"means: comparison {cp:.4f} -> {cq:.4f}, treated {tp:.4f} -> {tq:.4f}")
print(f"naive {naive:.4f}, trend {trend:.4f}, DiD {did:.4f}; rounded-means DiD {did_r}")
print("OLS:", {k: round(v, 4) for k, v in b.items()}, "HC1 se", round(ols.se()["txp"], 4), "R2", round(ols._r2, 4))
print("TWFE se:", {k: round(v, 4) for k, v in se.items()}, "t:", {k: round(v, 2) for k, v in tstat.items()})
print("cov:", round(cov.coef()["txp"], 4), round(cov.se()["txp"], 4), round(cov.pvalue()["female_share"], 4))
print("event study:", {k: round(v, 3) for k, v in sorted(esc.items())})
print(f"t crit (df {G - 1}) {tcrit:.4f}; thresholds", {k: round(tcrit * v, 4) for k, v in se.items()})


def did2x2(t0, t1, c0, c1):
    return (t1 - t0) - (c1 - c0)


# ---------------------------------------------------------------- 2. CHECKS
# P03: counterfactual = treated pre + comparison change; distractors: comparison post level, trend only,
# treated post minus trend.
check("P03 key 56 = 50 + (66 − 60)", 50 + (66 - 60) == 56)
check("P03 distractors 66 (comparison post), 6 (trend only), 64 (70 − 6)", (66, 66 - 60, 70 - (66 - 60)) == (66, 6, 64))
# P04 / E03 / E05: the tutorial 2x2
check("group means print as 71.22, 82.10, 60.17, 96.37", [f(r[k]) for k in ("cp", "cq", "tp", "tq")] == ["71.22", "82.10", "60.17", "96.37"]
      and all(post_has(x) for x in ("71.22", "82.10", "60.17", "96.37")))
check("P04 key 25.32 = 36.20 − 10.88 (rounded means)", f(did_r) == "25.32" and f(naive_r) == "36.20" and f(trend_r) == "10.88"
      and post_has("36.20 - 10.88 = 25.32"))
check("P04 distractor 14.27 = 96.37 − 82.10 (post-period gap)", f(r["tq"] - r["cq"]) == "14.27")
check("unrounded DiD is 25.315 and the trend 10.886", f(did, 3) == "25.315" and f(trend, 3) == "10.886")
check("E03 key 71.05 = 60.17 + 10.88", f(r["tp"] + trend_r) == "71.05" and post_has("71.05"))
check("E03 distractor 49.29 = 60.17 − 10.88 (subtracted the trend)", f(r["tp"] - trend_r) == "49.29")
check("E05 key: 36.20 / 25.32 ≈ 1.43 → about 43 percent", round(36.20 / 25.32 - 1, 2) == 0.43 and post_has("43%"))
check("E05 distractors: 10.88/36.20 ≈ 30 % (wrong base), 25.32/36.20 ≈ 70 % (share), 143 % (ratio)",
      round(10.88 / 36.20 * 100) == 30 and round(25.32 / 36.20 * 100) == 70 and round(36.20 / 25.32 * 100) == 143)
# P05: overstatement in percent of the DiD estimate
check("P05 key 25 percent = (30 − 24) / 24", (30 - 24) / 24 == 0.25)
check("P05 distractors 6 (points), 80 percent (24/30), 125 percent (30/24)", (30 - 24, 24 / 30, 30 / 24) == (6, 0.8, 1.25))
# P06: level gap
check("P06 feedback: treated start 11.05 below (60.17 versus 71.22)", f(r["cp"] - r["tp"]) == "11.05" and post_has("11.05"))
# P10/P11/E10: OLS coefficients
check("OLS coefficients print as 71.215, −11.049, 10.886, 25.315",
      [f(b[k], 3) for k in ("Intercept", "treated", "post", "txp")] == ["71.215", "−11.049", "10.886", "25.315"])
check("P11 key 60.166 = α + β1", f(b["Intercept"] + b["treated"], 3) == "60.166"
      and f(71.215 - 11.049, 3) == "60.166")
check("P11 distractors 71.215 (α), 82.101 (α + β2), 96.367 (all four)",
      f(71.215 + 10.886, 3) == "82.101" and f(71.215 - 11.049 + 10.886 + 25.315, 3) == "96.367")
check("E11 key 54.0 = 50 − 4 + 6 + 2; distractors 52 (no β3), 58 (no β1), 48 (no β2)",
      (50 - 4 + 6 + 2, 50 - 4 + 6, 50 + 6 + 2, 50 - 4 + 2) == (54, 52, 58, 48))
# P13: OLS vs TWFE
check("P13: estimate 25.315 in both; SE 0.615 (HC1 OLS) → 0.585 (CRV1 TWFE)",
      f(b["txp"], 3) == f(twfe["CRV1"].coef()["txp"], 3) == "25.315"
      and f(ols.se()["txp"], 3) == "0.615" and f(se["CRV1"], 3) == "0.585")
# P14 / P21 / E21: covariate model
check("covariate model: 25.328 (0.605); female_share −3.216 (8.700), p = 0.714",
      f(cov.coef()["txp"], 3) == "25.328" and f(cov.se()["txp"], 3) == "0.605"
      and f(cov.coef()["female_share"], 3) == "−3.216" and f(cov.se()["female_share"], 3) == "8.700"
      and f(cov.pvalue()["female_share"], 3) == "0.714")
check("E21 A: the covariate moves the estimate by less than 0.02 (0.013)",
      abs(cov.coef()["txp"] - twfe["CRV1"].coef()["txp"]) < 0.02 and f(cov.coef()["txp"] - twfe["CRV1"].coef()["txp"], 3) == "0.013")
check("R² 0.989 (OLS), 0.995 (both TWFE)", f(ols._r2, 3) == "0.989" and f(twfe["CRV1"]._r2, 3) == "0.995" and f(cov._r2, 3) == "0.995")
check("all models use 70 observations", ols._N == twfe["CRV1"]._N == cov._N == 70)
# P15: first differences
check("P15: first-difference slope 25.315, intercept 10.886", f(fd.coef()["treated"], 3) == "25.315" and f(fd.coef()["Intercept"], 3) == "10.886")
# E16 / P18 / E19: the four variance estimators
check("E16 SEs 0.607, 0.585, 0.585, 0.637", [f(se[k], 3) for k in ("iid", "HC1", "CRV1", "CRV3")] == ["0.607", "0.585", "0.585", "0.637"])
check("P18 key ≈ 1.3 = 2.032 × 0.637 (also from exact values)", f(2.032 * 0.637, 1) == "1.3" and f(tcrit * se["CRV3"], 1) == "1.3"
      and f(tcrit, 3) == "2.032" and post_has("1.30"))
check("P18 distractors 1.2 (CRV1 SE), 0.3 (divided), 0.6 (SE alone)",
      f(2.032 * 0.585, 1) == "1.2" and f(0.637 / 2.032, 1) == "0.3" and f(0.637, 1) == "0.6")
check("E16 B feedback: smallest t-statistic 39.72 (CRV3)", f(tstat["CRV3"]) == "39.72")
check("E18: t = 2.4 / 1.0 = 2.4 > 2.05 and 2.4 / 1.3 ≈ 1.85 < 2.05", 2.4 / 1.0 > 2.05 > 2.4 / 1.3 and f(2.4 / 1.3) == "1.85")
# E02 / E04: Suppose 2x2 scenarios
check("E02 key 11 = (58 − 50) − (52 − 55); distractors 5 (sign dropped), 8 (naive), 6 (post gap)",
      did2x2(50, 58, 55, 52) == 11 and (8 - 3, 58 - 50, 58 - 52) == (5, 8, 6))
check("E04 key −19 = (25 − 41) − (49 − 46); distractors −16 (naive), −24 (post gap), −13 (sign of the comparison change flipped)",
      did2x2(41, 25, 46, 49) == -19 and (25 - 41, 25 - 49, (25 - 41) + (49 - 46)) == (-16, -24, -13))
check("E26 key 7 = 10 − 3; distractors 10 (trend ignored), 13 (trend added), −3 (gap in trends only)",
      (10 - 3, 10, 10 + 3, -3) == (7, 10, 13, -3))
check("E24 scenario: lags 0.3, 0.5, 8.1, 8.4 (delay of about two periods)", max(0.3, 0.5) < 1 < min(8.1, 8.4))
check("P21 B: female_share t ≈ −0.37 (−3.216 / 8.700)", f(-3.216 / 8.700) == "−0.37" and f(cov.tstat()["female_share"]) == "−0.37")
check("P30 distractor: the common trend 10.88", f(trend_r) == "10.88")
# P29: scores above 100
check("P29: 27 of 280 exceed 100, all treated and post", int((ev["gpa"] > 100).sum()) == 27 and len(ev) == 280
      and bool(((ev["gpa"] > 100) <= ((ev["treated"] == 1) & (ev["post"] == 1))).all()) and post_has("27 of the 280"))
# P30: placebo
check("P30 feedback: placebo 0.287 (p = 0.485)", f(plac.coef()["fake_txp"], 3) == "0.287" and f(plac.pvalue()["fake_txp"], 3) == "0.485")
# E22 / E24: event study
check("E22 / E24 lags 25.03, 24.71, 24.77, 25.70", [f(esc[k]) for k in (0.0, 1.0, 2.0, 3.0)] == ["25.03", "24.71", "24.77", "25.70"])
check("P25 explanation leads 0.34, −0.32, 0.59", [f(esc[k]) for k in (-4.0, -3.0, -2.0)] == ["0.34", "−0.32", "0.59"])
check("E17: 35 clusters, 10 treated, 70 observations", G == 35 and int(df.groupby("id")["treated"].first().sum()) == 10 and len(df) == 70)

# Revision 2026-12-07 (labs out of scope): P26, P27, E27, E30 replaced; E25, E26 re-anchored
ev_pre = ev[ev["post"] == 0].groupby(["id"])["gpa"].mean()
coll = ev.groupby(["id", "post"], as_index=False).agg(gpa=("gpa", "mean"), treated=("treated", "first"))
coll["txp"] = coll["treated"] * coll["post"]
fit_col = pf.feols("gpa ~ txp | id + post", data=coll, vcov={"CRV1": "id"})
post_avg = sum(esc[k] for k in (0.0, 1.0, 2.0, 3.0)) / 4
pre_avg = sum(esc[k] for k in (-4.0, -3.0, -2.0)) / 4   # the zero reference period counts as the fourth
check("P26: collapsed DiD 24.897 (SE 0.282) = avg post coefs 25.05 − avg pre coefs with the zero reference 0.15",
      f(fit_col.coef()["txp"], 3) == "24.897" and f(fit_col.se()["txp"], 3) == "0.282" and f(post_avg) == "25.05"
      and f(pre_avg) == "0.15" and math.isclose(post_avg - pre_avg, fit_col.coef()["txp"], abs_tol=1e-6) and post_has("24.897"))
check("P27: timeToTreat is missing for every comparison school and runs −4 to 3 for treated ones",
      ev.loc[ev["treated"] == 0, "timeToTreat"].isna().all() and sorted(ev.loc[ev["treated"] == 1, "timeToTreat"].unique()) == [-4, -3, -2, -1, 0, 1, 2, 3])
check("E27: treatment is simultaneous and absorbing (every treated school starts at time 5 and stays treated)",
      ev.loc[ev["treated"] == 1].groupby("id").apply(lambda g: g.loc[g["txp"] == 1, "time"].min()).nunique() == 1
      and (ev.loc[(ev["treated"] == 1) & (ev["post"] == 1), "txp"] == 1).all() and (ev.loc[ev["treated"] == 0, "txp"] == 0).all())
check("E30: manual DiD with rounded means 25.32; with unrounded means 25.315 = the regression coefficient",
      f(did_r) == "25.32" and f(did, 3) == f(b["txp"], 3) == "25.315" and post_has("With unrounded means, the DiD is 25.315"))
check("E25 / E26: re-anchored items cite Sections 5.1 and 11.4; the post states limited pre-test power", post_has("limited power to detect small violations"))

# ---------------------------------------------------------------- 3. CLAIMS
check("CLAIM: the comparison schools rose (P02)", cq > cp)
check("CLAIM: the point estimate is identical under all four variance estimators (E16 A false)",
      len({round(m.coef()["txp"], 10) for m in twfe.values()}) == 1)
check("CLAIM: CRV3 SE is the largest; iid is not the smallest (E16 A, B)", max(se, key=se.get) == "CRV3" and min(se, key=se.get) != "iid")
check("CLAIM: HC1 and CRV1 SEs nearly equal (E16 C)", abs(se["HC1"] - se["CRV1"]) < 0.001)
check("CLAIM: OLS HC1 SE (0.615) is the largest of the three table columns (E21 B)", ols.se()["txp"] > max(se["CRV1"], cov.se()["txp"]))
check("CLAIM: R² higher with fixed effects (E21 D)", twfe["CRV1"]._r2 > ols._r2 and cov._r2 > ols._r2)
check("CLAIM: female_share far from significant (P21 B)", cov.pvalue()["female_share"] > 0.5)
check("CLAIM: columns (1) and (3) differ by far less than one SE (E21 E false)",
      abs(cov.coef()["txp"] - b["txp"]) < min(ols.se()["txp"], cov.se()["txp"]))
check("CLAIM: the t-statistic is smallest under CRV3 (E16 B)", min(tstat, key=tstat.get) == "CRV3")
check("E16 A false: CRV3 interval only about 9 percent wider than CRV1 (0.637 / 0.585 ≈ 1.09), not twice",
      f(se["CRV3"] / se["CRV1"]) == "1.09" and f(0.637 / 0.585) == "1.09")
check("CLAIM: the post calls the TWFE R² of 0.995 unrealistically high, not a sign of credibility (E21 E false)",
      post_has("unrealistically high") and post_has("the credibility comes from the design"))
check("CLAIM: significant at 5 percent under all four (E16 C)", min(tstat.values()) > tcrit)
check("CLAIM: post calls the event-study bars pointwise, not simultaneous (E19)", post_has("pointwise 95% confidence interval") and post_has("not a continuous or simultaneous band"))
check("CLAIM: already-treated units serve as controls under staggered TWFE (E28)", post_has("already-treated units end up serving as controls"))
check("CLAIM: leads insignificant (all p > 0.17)", all(esp[k] > 0.17 for k in (-4.0, -3.0, -2.0)))
check("CLAIM: lags stay between 24.71 and 25.70, first lag not the smallest (immediate, flat)",
      24.7 < min(esc[k] for k in (0.0, 1.0, 2.0, 3.0)) and max(esc[k] for k in (0.0, 1.0, 2.0, 3.0)) < 25.71)
check("CLAIM: every school appears in both periods (balanced)", bool((df.groupby("id").size() == 2).all()))
check("CLAIM: treatment starts in the same period for every treated school (P28)",
      ev.loc[ev["treated"] == 1].groupby("id").apply(lambda g: g.loc[g["post"] == 1, "time"].min()).nunique() == 1)
check("CLAIM: post prints CRV3 is jackknife leave-one-school-out", post_has("leaving out one school at a time"))
check("CLAIM: post says single-digit effects are typical in real programs (E29 C)", post_has("single-digit effects"))
check("CLAIM: post says the 10 treated clusters matter most (E17)", post_has("**10 treated clusters**"))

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
