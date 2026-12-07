#!/usr/bin/env python3
"""Fact-check for .claude/skills/write-quiz/banks/<slug>.json: every number and claim in the bank.

Copy to .claude/skills/write-quiz/checks/<slug>_factcheck.py, set SLUG, then fill the blocks:

  0. TUTORIAL OUTPUTS  the canonical numbers, read from the files the tutorial script wrote
                       (content/tutorials/<slug>/*_results.json, the CSV tables), never copied from the
                       prose. Note the post section where each number appears.
  1. FACTS     the method as small functions (a weighted average of donors, a gap, the ATT, an MSPE
               ratio, a rank to a permutation p-value, ...) and the EXACT values every item needs (print
               a facts sheet). Write the bank only from these printed values, rounding from the exact
               value (never re-round an already rounded number).
  2. CHECKS    one check per number quoted in the bank, in the same rounding the bank uses, including
               every distractor's arithmetic (each distractor value is the result of a NAMED mistake:
               "divided by the actual instead of the synthetic mean", "used 1/38 instead of 1/39", ...).
               Each check also confirms that the post prints the same rounded number (post_has()).
  3. CLAIMS    one check per qualitative claim an item relies on (an ordering, "California ranks first",
               "the p-value cannot fall below 1/N", "the gap is negative in every post year"), verified
               from the outputs or numerically rather than taken from the prose.

Pitfalls: Python's round() rounds halves to even (round(62.5) == 62), so compare f-strings or exact
values for .5 cases; "x% lower" vs "x percentage points lower"; packs vs percent; a product of rounded
shown factors must equal the shown result (or show the factors symbolically).

Run (from the site root):
    .venv/bin/python -I .claude/skills/write-quiz/checks/<slug>_factcheck.py      (exit 1 on any failure)
"""

import csv
import json
import re
import sys
from pathlib import Path

SLUG = "<slug>"  # <- set me, e.g. "python_sc101"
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
    """The post prints this exact string (e.g. a rounded number with its sign: '−18.98')."""
    return text in POST


def read_csv(name: str) -> list[dict]:
    with open(TUT / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------- 0. TUTORIAL OUTPUTS
# R = json.loads((TUT / "xxx_results.json").read_text(encoding="utf-8"))
# att = R["baseline"]["att"]                       # Section 7.5

# ---------------------------------------------------------------- 1. FACTS
# def pvalue(rank, n):
#     """Permutation p-value: share of units with a ratio at least as large as the treated unit."""
#     return rank / n
# print(f"ATT={att:.6f}")

# ---------------------------------------------------------------- 2. CHECKS
# check("E07 key: ATT = -18.98 packs", f"{att:.2f}" == "-18.98" and post_has("−18.98"))

# ---------------------------------------------------------------- 3. CLAIMS
# check("California ranks first by MSPE ratio", ranks["California"] == 1)

# ---------------------------------------------------------------- report
bank = json.loads((SKILL_DIR / "banks" / f"{SLUG}.json").read_text(encoding="utf-8"))
for label, ok in checks.items():
    print(("OK  " if ok else "FAIL"), label)
nums = set()
for s_ in ("practice", "exam"):
    for item in bank[s_]:
        blob = json.dumps({k: v for k, v in item.items() if k != "id"}, ensure_ascii=False)
        blob = re.sub(r"\\\\[a-zA-Z]+", " ", blob)  # drop KaTeX commands such as \frac, \bar
        nums.update(n.rstrip(".,") for n in re.findall(r"\d[\d,]*\.?\d*", blob))
print("\nNumbers quoted in the bank (each must trace to a check above or be self-evident):")
print(", ".join(sorted(nums, key=lambda x: float(x.replace(",", "") or 0))))
failed = [k for k, ok in checks.items() if not ok]
print(f"\n{len(checks) - len(failed)}/{len(checks)} checks passed")
sys.exit(1 if failed or not checks else 0)
