#!/usr/bin/env python3
"""Fact-check for .claude/skills/write-quiz/banks/python_sc101.json: every number and claim in the bank.

Block 0 reads the canonical outputs of the tutorial (sc101_results.json and the CSV tables written by
script.py), never the prose. Block 1 recomputes the derived values. Block 2 checks every number the bank
quotes (keys and distractors, each distractor tied to a named mistake), and post_has() confirms that the
post prints the same rounded number where the bank attributes it to the tutorial. Block 3 checks the
claims the items rely on.

Run (from the site root):
    .venv/bin/python -I .claude/skills/write-quiz/checks/python_sc101_factcheck.py      (exit 1 on any failure)
"""

import csv
import json
import math
import re
import sys
from pathlib import Path

SLUG = "python_sc101"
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
    """Rounded with the post's minus sign."""
    return f"{x:.{d}f}".replace("-", "−")


def read_csv(name: str) -> list[dict]:
    with open(TUT / name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


# ---------------------------------------------------------------- 0. TUTORIAL OUTPUTS
R = json.loads((TUT / "sc101_results.json").read_text(encoding="utf-8"))
B = R["baseline"]
STATES, YEARS, SALES = R["states"], R["years"], R["cigsale"]
T0, T1 = R["meta"]["t0"], R["meta"]["t1"]                       # 19 and 12 (Section 5.3)
CA = STATES.index("California")
W = dict(zip(STATES, B["weights"]))                              # Section 7.3
att, att_pct = B["att"], B["att_percent"]                        # Section 7.6
pre_rmse, pre_mspe, post_mspe = B["pre_rmse"], B["pre_mspe"], B["post_mspe"]   # Sections 7.2, 8.1
naive = B["naive"]                                               # Section 4
bal = B["balance"]                                               # Section 7.4
gap = B["gap"]                                                   # Sections 5.3, 7.5
synth = B["synthetic"]
placebo = read_csv("placebo_mspe.csv")                           # Sections 8.3, 8.4
loo = read_csv("loo_results.csv")                                # Section 10
tour = {r["key"]: r for r in read_csv("estimator_tour.csv")}     # Section 12
intime = {int(r["fake_year"]): r for r in read_csv("intime_summary.csv")}   # Section 9.2
PW = R["pointwise"]                                              # Section 8.6
STATA = R["stata"]

# ---------------------------------------------------------------- 1. FACTS
ca_pre, ca_post = naive["california_pre"], naive["california_post"]
da_pre, da_post = naive["donor_average_pre"], naive["donor_average_post"]
ca_change, da_change = ca_post - ca_pre, da_post - da_pre
did = ca_change - da_change
synth_post_mean = sum(synth[T0:]) / T1
log_gap = bal["synthetic"][0] - bal["treated"][0]
ratios = sorted(((float(r["ratio"]), r["unit"]) for r in placebo), reverse=True)
rank_ca = [u for _, u in ratios].index("California") + 1
kept = [r for r in placebo if r["kept_cut2"] == "True"]
loo_att = {r["dropped"]: float(r["att"]) for r in loo}
utah_share = [W["Utah"] * SALES[STATES.index("Utah")][t] / synth[t] for t in range(len(YEARS))]


def pvalue(rank: int, n: int) -> float:
    """Equation 5: the treated unit counts itself, so p = rank / n."""
    return rank / n


print(f"ATT {att:.6f} ({att_pct:.4f} percent); pre RMSE {pre_rmse:.6f}; pre MSPE {pre_mspe:.6f}")
print(f"naive: CA {ca_pre:.4f} -> {ca_post:.4f} ({ca_change:.4f}); donors {da_pre:.4f} -> {da_post:.4f} ({da_change:.4f}); DiD {did:.4f}")
print(f"log gap {log_gap:.5f}; exp {math.exp(log_gap):.5f}; rank of CA {rank_ca} of {len(placebo)}; kept {len(kept)}")
print(f"Utah share of synthetic sales: {min(utah_share):.3f} to {max(utah_share):.3f}")

# ---------------------------------------------------------------- 2. CHECKS (in bank order)
# P01 / E02 naive comparisons (Section 4)
check("P01 stem: CA before-after drop 55.86", f(-ca_change) == "55.86" and post_has("55.86"))
check("P01 fb: donor average fell by 28.51", f(-da_change) == "28.51" and post_has("28.51"))
check("P02 key: DiD (80-120)-(110-130) = -20", (80 - 120) - (110 - 130) == -20)
check("P02 distractors: before-after -40, post gap -30, pre gap -10", (80 - 120, 80 - 110, 120 - 130) == (-40, -30, -10))
check("E02 stem numbers 116.21, 60.35, 130.57, 102.06",
      (f(ca_pre), f(ca_post), f(da_pre), f(da_post)) == ("116.21", "60.35", "130.57", "102.06")
      and post_has("116.21") and post_has("60.35") and post_has("130.57") and post_has("102.06"))
check("E02 key: DiD -27.35 (from the outputs and from the printed rounded values)",
      f(did) == "−27.35" and f((60.35 - 116.21) - (102.06 - 130.57)) == "−27.35" and post_has("−27.35"))
check("E02 distractor: before-after -55.86", f(60.35 - 116.21) == "−55.86")
check("E02 distractor: the two changes added, -84.37", f((60.35 - 116.21) + (102.06 - 130.57)) == "−84.37")
check("E02 distractor: the donor change alone, -28.51", f(102.06 - 130.57) == "−28.51")
check("E02 expl: donor change -28.51", f(102.06 - 130.57) == "−28.51")
# P04 / E04 weighted average and convexity (Sections 5.1, 5.3)
check("P04 key: 0.5*60 + 0.3*100 + 0.2*150 = 90", close(0.5 * 60 + 0.3 * 100 + 0.2 * 150, 90))
check("P04 distractor: simple average 103.33", f((60 + 100 + 150) / 3) == "103.33")
check("P04 distractor: reversed pairing 117", close(0.2 * 60 + 0.3 * 100 + 0.5 * 150, 117))
check("E04 key: 50 lies below the lowest donor (55); 56, 90 and 139 lie inside [55, 140]",
      50 < 55 and all(55 <= v <= 140 for v in (56, 90, 139)))
# P05 / E05 weights (Section 7.3)
w5 = {s: round(W[s], 3) for s in ("Utah", "Nevada", "Montana", "Colorado", "Connecticut")}
check("E05 stem weights 0.335, 0.236, 0.202, 0.160, 0.068",
      w5 == {"Utah": 0.335, "Nevada": 0.236, "Montana": 0.202, "Colorado": 0.160, "Connecticut": 0.068})
check("E05 A: printed weights sum to 1.001", f(sum(w5.values()), 3) == "1.001")
check("P05/E05: 5 of 38 donors positive, 33 zero", sum(1 for s, w in W.items() if w > 1e-6 and s != "California") == 5
      and sum(1 for s, w in W.items() if w <= 1e-6 and s != "California") == 33)
check("E05 B false: Utah supplies at most a quarter of synthetic sales in every year", max(utah_share) < 0.26)
check("E05 expl: Utah share between about one fifth and one quarter", 0.18 < min(utah_share) and max(utah_share) < 0.25)
utah_mean = sum(SALES[STATES.index("Utah")]) / len(YEARS)
check("E05 C: Utah has the lowest average sales of all states",
      all(utah_mean <= sum(SALES[i]) / len(YEARS) for i in range(len(STATES))))
# P09 / E09 ATT (Section 5.3)
check("P09 key: mean of -2,-6,-10,-18 = -9; sum -36; last -18; first&last -10",
      (sum([-2, -6, -10, -18]) / 4, sum([-2, -6, -10, -18]), (-2 - 18) / 2) == (-9, -36, -10))
g6 = [-2, -7, -9, -12, -14, -16]
check("E09 key: mean -10; sum -60; last -16; first year left out -11.6",
      (sum(g6) / 6, sum(g6), g6[-1]) == (-10, -60, -16) and f(sum(g6[1:]) / 5, 1) == "−11.6")
check("P10/P16/P26/E27 ATT -18.98 printed", f(att) == "−18.98" and post_has("−18.98"))
check("ATT equals the mean of the 12 post-treatment gaps", close(att, sum(gap[T0:]) / T1))
# E08 gap 1989 (Section 7.5)
check("E08: gap in 1989 is -7.59", f(gap[T0]) == "−7.59" and post_has("−7.59"))
# P12 / E12 RMSE and MSPE (Sections 7.2, 8.1)
g4 = [2, -2, 1, -1]
msq = sum(x * x for x in g4) / 4
check("P12 key: RMSE of 2,-2,1,-1 = 1.58; MSPE 2.5; mean 0; mean abs 1.5",
      f(math.sqrt(msq)) == "1.58" and msq == 2.5 and sum(g4) == 0 and sum(map(abs, g4)) / 4 == 1.5)
check("E12 stem: RMSE 1.754 and pre-period mean 116.21", f(pre_rmse, 3) == "1.754" and post_has("1.754") and f(ca_pre) == "116.21")
check("E12 key: RMSE is less than 2 percent of mean sales (1.51)", f(100 * 1.754 / 116.21) == "1.51" and 1.754 / 116.21 < 0.02)
pre_gaps = gap[:T0]
check("E12 A false: the yearly misses are not all 1.754 (largest 5.90 in 1970)",
      f(max(abs(g) for g in pre_gaps)) == "5.90" and abs(pre_gaps[0]) == max(abs(g) for g in pre_gaps) and post_has("5.90"))
check("E12 D false: unexplained share of variation is 1 - R2 = 2.4 percent, not 1.754", f(100 * (1 - B["r2"]), 1) == "2.4")
check("pre-treatment MSPE 3.08 is the square of the RMSE", f(pre_mspe) == "3.08" and f(1.754 ** 2) == "3.08")
check("RMSE is the root of the pre-treatment MSPE", close(pre_rmse ** 2, pre_mspe, 1e-9))
# P15 / E15 logs (Section 7.4)
check("P15 key: exp(-0.5) -> about 39 percent lower; ratio 0.61; percent of logs 5", f(100 * (1 - math.exp(-0.5)), 0) == "39"
      and f(math.exp(-0.5)) == "0.61" and close(0.5 / 10.0 * 100, 5))
check("P15: the log shortcut (50) is farther from the exact 39.3 than the key", abs(39.35 - 39) < abs(39.35 - 50))
check("E15 stem: 10.0766 and 9.8585", f(bal["treated"][0], 4) == "10.0766" and f(bal["synthetic"][0], 4) == "9.8585"
      and post_has("10.0766") and post_has("9.8585"))
lvl = 100 * (1 - math.exp(9.8585 - 10.0766))
check("E15 key: about 20 percent lower (exact 19.6)", f(lvl, 1) == "19.6" and abs(lvl - 20) < abs(lvl - 22))
check("E15 distractor 22: the log gap read as percent (21.8)", f(100 * (10.0766 - 9.8585), 1) == "21.8")
check("E15 distractor 2: percent gap of the logs (2.16)", f(100 * (10.0766 - 9.8585) / 10.0766) == "2.16" and post_has("−2.16"))
check("E15 expl: 0.218 log points, exp 0.804", f(10.0766 - 9.8585, 3) == "0.218" and f(math.exp(-0.2181), 3) == "0.804")
# P16 / E16 ATT in percent (Section 7.6)
check("P16 key: 18.98 / (60.35 + 18.98) = 23.9 percent", f(100 * 18.98 / (60.35 + 18.98), 1) == "23.9"
      and f(-att_pct, 1) == "23.9" and post_has("23.9 percent"))
check("P16: mean synthetic sales 79.33", f(synth_post_mean) == "79.33" and f(60.35 + 18.98) == "79.33")
check("P16 distractors: 31.4 (actual base), 16.3 (pre-period base)", f(100 * 18.98 / 60.35, 1) == "31.4" and f(100 * 18.98 / 116.21, 1) == "16.3")
check("E16 key 25 percent; distractors 33.3 (actual base), 18.8 (pre base 80), 15 (units)",
      close(100 * 15 / 60, 25) and f(100 * 15 / 45, 1) == "33.3" and f(100 * 15 / 80, 1) == "18.8")
# P17-P19 / E17-E19 ratios and p-values (Sections 8.1-8.3)
check("E17: 200/2 = 100, 200/20 = 10, inverted 0.01 and 0.1", (200 / 2, 200 / 20, 2 / 200, 20 / 200) == (100, 10, 0.01, 0.1))
check("P18 key 25; distractors 5 (root), 96 (difference), 0.04 (inverted)", (100 / 4, math.sqrt(100 / 4), 100 - 4, 4 / 100) == (25, 5, 96, 0.04))
check("E18 key 81; distractors 9 (RMSPE ratio), 16 (RMSE difference), 320 (MSPE difference)",
      (18 ** 2 / 2 ** 2, 18 / 2, 18 - 2, 18 ** 2 - 2 ** 2) == (81, 9, 16, 320))
check("P19 key 0.12; distractors 0.08 (2/25), 0.125 (3/24), 0.04 (1/25)",
      (pvalue(3, 25), 2 / 25, 3 / 24, 1 / 25) == (0.12, 0.08, 0.125, 0.04))
check("E19 key 0.111 (2/18); distractors 0.056 (1/18), 0.118 (2/17), 0.059 (1/17)",
      f(pvalue(2, 18), 3) == "0.111" and f(1 / 18, 3) == "0.056" and f(2 / 17, 3) == "0.118" and f(1 / 17, 3) == "0.059")
check("P20: p = 1/39 = 0.026 for California (rank 1 of 39)", rank_ca == 1 and len(placebo) == 39
      and f(pvalue(rank_ca, 39), 3) == "0.026" and post_has("0.026"))
check("E20 expl: outcome-only -19.51, rank 3, p 0.077; baseline rank 1",
      f(float(tour["vanillasc_outcome"]["att"])) == "−19.51" and "rank 3, p 0.0769" in tour["vanillasc_outcome"]["inference"]
      and f(3 / 39, 3) == "0.077" and "rank 1" in tour["vanillasc_adh"]["inference"])
# P22 / E22 cut(2) (Section 8.4)
check("P22: threshold 2*3 = 6 < 7", 2 * 3 == 6 and 7 > 6 and 7 < 3 ** 2)
mspes = [1.0, 3.5, 4.6, 5.0, 9.6]
check("E22 key: threshold 2 x 2.4 = 4.8 removes 2 (5.0, 9.6); distractors 3 (reversed: at or below), 4 (cut(1)), 1 (squared 5.76)",
      close(2 * 2.4, 4.8) and sum(m > 4.8 for m in mspes) == 2 and sum(m <= 4.8 for m in mspes) == 3
      and sum(m > 2.4 for m in mspes) == 4 and sum(m > 2.4 ** 2 for m in mspes) == 1 and all(m != 4.8 for m in mspes))
check("E22: cut(2) drops a placebo whose MSPE exceeds twice that of the treated state (wording of the post)",
      post_has("drops every placebo whose pre-treatment MSPE exceeds twice that of California"))
# P23 / E23 cut trade-offs
check("P23: cut(2) keeps 20 of 39, California first, p 1/20 = 0.050", len(kept) == 20
      and R["placebo"]["p_cut"] == 0.05 and post_has("1/20 = 0.050"))
lab = {r["cutoff"]: r for r in R["lab_scenarios"]["cutoff"]["results"]}
check("E23: cut(1.5) keeps 14 states, cut(2) keeps 20", lab[1.5]["n_kept"] == 14 and lab[2]["n_kept"] == 20)
check("E23: a tighter cutoff (1.5) keeps no more states than cut(2) and California stays first",
      lab[1.5]["n_kept"] <= lab[2]["n_kept"] and lab[1.5]["rank"] == 1)
check("E23: the floor 1/N rises (or stays) when the cutoff tightens", 1 / lab[1.5]["n_kept"] >= 1 / lab[2]["n_kept"])
# P24 / E24 pointwise (Section 8.6)
check("P24: left-sided p at its floor 1/20 = 0.050 in 9 of 12 years", PW["n_kept"] == 20 and PW["min_p"] == 0.05 and PW["n_left_min"] == 9)
check("E24: with 25 states, left = 1/25 (only the treated gap <= -20), two-sided = 2/25 (|+24| >= 20)",
      sum(1 for g in [-20, 24] if g <= -20) == 1 and sum(1 for g in [-20, 24] if abs(g) >= 20) == 2)
# P25 / E25 in-time design (Section 9.1)
check("P25: the 1984 fake start fails on the beer window", R["intime"]["error_1984"]["type"] == "MlsynthDataError")
check("E25: with a fake start in 1985, cigsale_1988 is dropped",
      "cigsale_1988" not in intime[1985]["predictors"].split() and "cigsale_1980" in intime[1985]["predictors"].split())
check("P25 distractor: the 1985 fit uses 15 fitting years", 1985 - 1970 == 15)
# P26 / E26 in-time reading (Section 9.2)
fake, post85 = float(intime[1985]["fake_gap_mean"]), float(intime[1985]["post_gap_mean"])
check("P26 stem: -5.97 and -18.75", f(fake) == "−5.97" and f(post85) == "−18.75" and post_has("−5.97") and post_has("−18.75"))
check("P26/E26: fake gap is 0.31 of the baseline ATT (about one third)", f(fake / att) == "0.31" and post_has("0.31 times"))
check("E26 key: -2 / -20 = 0.10 < 0.31; crossed distractors use 10 (inverted)", (-2 / -20, -20 / -2) == (0.1, 10.0) and 0.10 < 0.31)
# P27 / E27 leave-one-out (Section 10)
check("P27: without Utah, ATT -17.52, RMSE 2.584, New Mexico 0.614",
      f(loo_att["Utah"]) == "−17.52" and f(float(loo[0]["pre_rmse"]), 3) == "2.584" and "New Mexico 0.6142" in loo[0]["weights"])
check("E27 stem: range -19.29 to -17.52", f(min(loo_att.values())) == "−19.29" and f(max(loo_att.values())) == "−17.52")
check("E27 key: largest move from the baseline 1.46 < 1.5", f(max(abs(a - att) for a in loo_att.values())) == "1.46" and post_has("1.46 packs"))
# P28 / E28 Stata (Section 11)
check("P28: rounded Stata weights reproduce the Stata ATT -19.0018", f(B["stata_w"]["att"], 4) == "−19.0018"
      and f(STATA["baseline"]["att"], 4) == "−19.0018" and post_has("−19.0018"))
check("E28: R-squared 0.976 (mlsynth) vs 0.974 (Stata definition), same gaps",
      f(B["r2"], 3) == "0.976" and f(B["r2_stata_definition"], 3) == "0.974" and f(STATA["baseline"]["r2"], 3) == "0.974")
# P29 / E29 tour (Section 12)
t = {k: float(v["att"]) for k, v in tour.items()}
check("E29 stem ATTs -18.98, -19.51, -15.61, -21.39",
      [f(t[k]) for k in ("vanillasc_adh", "vanillasc_outcome", "sdid", "clustersc_pcr")] == ["−18.98", "−19.51", "−15.61", "−21.39"])
check("E29 A: every estimate is a reduction of more than 15 packs", all(v < -15 for v in t.values() if v is not None) and max(
      t[k] for k in ("vanillasc_adh", "vanillasc_outcome", "sdid", "clustersc_pcr")) < -15)
check("E29 C: span almost 6 packs (5.7 to 6)", 5.7 < t["sdid"] - t["clustersc_pcr"] < 6)
check("E29 E: CLUSTERSC is the most negative and has negative weights",
      t["clustersc_pcr"] == min(t[k] for k in ("vanillasc_adh", "vanillasc_outcome", "sdid", "clustersc_pcr"))
      and "negative" in tour["clustersc_pcr"]["donors"])
check("P29 stem RMSEs 1.656, 1.754, 1.503; 11 negative weights; sum 0.918",
      [f(float(tour[k]["pre_rmse"]), 3) for k in ("vanillasc_outcome", "vanillasc_adh", "clustersc_pcr")] == ["1.656", "1.754", "1.503"]
      and "11 negative" in tour["clustersc_pcr"]["donors"] and post_has("0.918"))

check("E25 B false: the 1985 design keeps lagged sales in 1975 and 1980 (six predictors)",
      len(intime[1985]["predictors"].split()) == 6 and "cigsale_1975" in intime[1985]["predictors"].split())
check("E21 A false: sales of California are complete through 2000", len(SALES[CA]) == 31 and all(v is not None for v in SALES[CA]))
check("E30 B false premise: leave-one-out range -19.29 to -17.52 describes California only", f(min(loo_att.values())) == "−19.29")

# ---------------------------------------------------------------- 3. CLAIMS
check("CLAIM: every post-treatment gap of California is negative", all(g < 0 for g in gap[T0:]))
check("CLAIM: synthetic California lies inside the donor range in every year (convexity)",
      all(min(SALES[STATES.index(s)][i] for s in w5) - 1e-9 <= synth[i] <= max(SALES[STATES.index(s)][i] for s in w5) + 1e-9
          for i in range(len(YEARS))))
check("CLAIM: sqrt preserves the ranking of the 39 MSPE ratios",
      [u for _, u in ratios] == [u for _, u in sorted(((math.sqrt(r), u) for r, u in ratios), reverse=True)])
check("CLAIM: California keeps rank 1 among the 20 kept states",
      max(kept, key=lambda r: float(r["ratio"]))["unit"] == "California")
check("CLAIM: the pre-treatment MSPE of California is unchanged by the filter (pre_rel = 1)",
      [r for r in placebo if r["unit"] == "California"][0]["pre_rel"] == "1")
check("CLAIM: every cutoff result keeps California first", all(r["rank"] == 1 for r in R["lab_scenarios"]["cutoff"]["results"]))
check("CLAIM: Stata and mlsynth V differ sharply while weights agree within 0.002",
      max(abs(a - b) for a, b in zip(B["v_weights"]["mlsynth"], B["v_weights"]["stata"])) > 0.2
      and max(abs(W[s] - STATA["baseline"]["weights"][s]) for s in w5) < 0.002)
check("CLAIM: the outcome-only fit has a lower RMSE but a worse placebo rank than the baseline",
      float(tour["vanillasc_outcome"]["pre_rmse"]) < float(tour["vanillasc_adh"]["pre_rmse"])
      and "rank 3" in tour["vanillasc_outcome"]["inference"])
check("CLAIM: the outcome-only ATT is larger in absolute value but its p-value is larger", abs(t["vanillasc_outcome"]) > abs(t["vanillasc_adh"]))
check("CLAIM: post-treatment mean of California 60.35 equals actual mean in effects_post",
      f(sum(float(r["actual"]) for r in read_csv("effects_post.csv")) / 12) == "60.35")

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
