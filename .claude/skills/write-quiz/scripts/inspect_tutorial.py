#!/usr/bin/env python3
"""Inspect a tutorial of carlos-mendez.org for the write-quiz skill.

Reads content/tutorials/<slug>/index.md and prints JSON with everything the skill needs to size and
blueprint a quiz:

  - scope    in-scope line ranges: the post without front matter, fenced code, "## References" and the
             setup section (the quiz tests concepts and results, never code)
  - counts   learning objectives + thematic "##" sections + learn cards (Predict first, Proof,
             Misconception) = units
  - sizing   n_items = units rounded UP to a multiple of 5, clamped to 20-30;
             minutes = 1.5 x n_items rounded UP to a multiple of 5; pass 80%
  - targets  type mix (~63% single / ~17% multi / ~20% tf) and
             difficulty mix (~15% recall / 35% understanding / 50% application)
  - lists    learning objectives, thematic sections, learn cards and exercises with their line ranges
             (Practice may adapt them, the Exam never restates them), and Stata-only blocks ("light":
             at most 1-2 items per set)
  - existing whether a bank / fact-check / page already exists

Usage (from the site root):
    .venv/bin/python -I .claude/skills/write-quiz/scripts/inspect_tutorial.py python_sc101
    .venv/bin/python -I .claude/skills/write-quiz/scripts/inspect_tutorial.py python_sc101 --table
"""

import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import quizcommon as Q  # noqa: E402

MIN_ITEMS, MAX_ITEMS, PASS_PCT, MIN_PER_ITEM = 20, 30, 80, 1.5
# "##" sections that are not thematic units (matched on the title without its number)
NOT_THEMATIC = re.compile(
    r"^(abstract|overview|introduction|setup.*|.*imports?|try it yourself.*|.*interactive.*lab.*|"
    r"common misconceptions|summary.*|key takeaways|takeaways|key concepts.*|exercises|references|further reading|"
    r"appendix.*|acknowledg.*)$", re.I)
OUT_OF_SCOPE = re.compile(r"^(references|further reading|setup.*|.*imports?)$", re.I)
CARD_RE = re.compile(r'class="learn-card[^"]*\b(predict|proof|misconception|solution)-card')
STATA_RE = re.compile(r"(stata|replication scorecard)", re.I)


def ceil5(x: float) -> int:
    return int(math.ceil(x / 5.0) * 5)


def size_quiz(units: int) -> tuple[int, int]:
    n_items = min(MAX_ITEMS, max(MIN_ITEMS, ceil5(units)))
    return n_items, ceil5(n_items * MIN_PER_ITEM)


def type_mix(n: int) -> dict:
    tf = round(0.20 * n)
    multi = round(0.17 * n)
    return {"single": n - tf - multi, "multi": multi, "tf": tf}


def difficulty_mix(n: int) -> dict:
    recall = round(0.15 * n)
    understanding = round(0.35 * n)
    return {"recall": recall, "understanding": understanding, "application": n - recall - understanding}


def strip_num(title: str) -> str:
    return re.sub(r"^\d+(\.\d+)*\.?\s+", "", title).strip()


def body_start(lines) -> int:
    """1-based line after the closing front-matter fence."""
    if lines and lines[0].strip() == "---":
        for i, line in enumerate(lines[1:], start=2):
            if line.strip() == "---":
                return i + 1
    return 1


def code_mask(lines):
    """Set of 1-based line numbers inside fenced code (fences included)."""
    mask, fence = set(), None
    for i, line in enumerate(lines, start=1):
        s = line.lstrip()
        if fence is None and (s.startswith("```") or s.startswith("~~~")):
            fence = s[:3]
            mask.add(i)
        elif fence is not None:
            mask.add(i)
            if s.startswith(fence):
                fence = None
    return mask


def headings(lines, level, start, mask):
    pre = "#" * level + " "
    heads = [(line[len(pre):].strip(), i) for i, line in enumerate(lines, start=1)
             if i >= start and i not in mask and line.startswith(pre)]
    return heads


def ranges(heads, end):
    return [(t, a, (heads[k + 1][1] - 1) if k + 1 < len(heads) else end) for k, (t, a) in enumerate(heads)]


def inspect(slug: str) -> dict:
    path = Q.source_path(slug)
    lines = path.read_text(encoding="utf-8").splitlines()
    start = body_start(lines)
    mask = code_mask(lines)
    h2 = ranges(headings(lines, 2, start, mask), len(lines))

    sections, out_ranges = [], []
    for title, a, b in h2:
        bare = strip_num(title)
        if OUT_OF_SCOPE.match(bare):
            out_ranges.append([a, b, title])
        elif not NOT_THEMATIC.match(bare):
            sections.append({"title": title, "lines": [a, b], "stata_only": bool(STATA_RE.search(bare))})

    # Learning objectives: bullets or numbered items under a heading that mentions "learning objectives" / "learning goals"
    goals = []
    for i, line in enumerate(lines, start=1):
        if i not in mask and re.match(r"^#{2,4} .*learning (objectives|goals)", line, re.I):
            for j in range(i, len(lines)):
                nxt = lines[j]
                if nxt.startswith("#"):
                    break
                m = re.match(r"^\s*(?:[-*]|\d+\.) +(.*)$", nxt)   # bullets or a numbered list
                if m:
                    goals.append({"line": j + 1, "text": re.sub(r"\*\*|`", "", m.group(1).strip())})
            break

    cards = {"predict": [], "proof": [], "misconception": [], "solution": []}
    for i, line in enumerate(lines, start=1):
        if i in mask:
            continue
        m = CARD_RE.search(line)
        if m:
            label = ""
            for j in range(i - 1, min(i + 4, len(lines))):
                s = re.sub(r"<[^>]+>", " ", lines[j])
                s = re.sub(r"\s+", " ", s).strip()
                s = re.sub(r"^(Predict first|Proof|Misconception|Solution)\s*", "", s)
                if s:
                    label = s
                    break
            cards[m.group(1)].append({"line": i, "label": label[:140]})

    exercises = [{"line": i, "text": re.sub(r"\*\*", "", line)[:120]} for i, line in enumerate(lines, start=1)
                 if i not in mask and re.match(r"^\*\*Exercise \d+", line)]
    stata_blocks = [{"line": i, "text": line[:100]} for i, line in enumerate(lines, start=1)
                    if i not in mask and re.match(r"^>\s*\*\*Stata", line)]

    n_cards = len(cards["predict"]) + len(cards["proof"]) + len(cards["misconception"])
    units = len(goals) + len(sections) + n_cards
    n_items, minutes = size_quiz(units)
    code_ranges, s0 = [], None
    for i in range(1, len(lines) + 2):
        if i in mask and s0 is None:
            s0 = i
        elif i not in mask and s0 is not None:
            code_ranges.append([s0, i - 1])
            s0 = None
    return {
        "slug": slug,
        "title": Q.tutorial_title(slug),
        "source": str(path.relative_to(Q.ROOT)),
        "lines": len(lines),
        "scope": {"body_starts": start, "excluded_sections": out_ranges, "code_cells": len(code_ranges)},
        "counts": {"learning_objectives": len(goals), "sections": len(sections), "cards": n_cards, "units": units},
        "sizing": {"n_items": n_items, "minutes": minutes, "pass_pct": PASS_PCT},
        "type_mix": type_mix(n_items),
        "difficulty_mix": difficulty_mix(n_items),
        "learning_objectives": goals,
        "sections": sections,
        "cards": cards,
        "exercises": exercises,
        "stata_blocks": stata_blocks,
        "existing": {"bank": Q.bank_path(slug).exists(), "factcheck": Q.check_path(slug).exists(),
                     "page": Q.page_path(slug).exists()},
    }


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.stderr.write("usage: inspect_tutorial.py <slug[,slug]> [--table]\n")
        return 2
    infos = [inspect(s) for s in Q.parse_selection(args)]
    if "--table" in sys.argv:
        print(f"{'slug':<32} {'lo':>3} {'sec':>4} {'card':>5} {'units':>6} {'items':>6} {'min':>4}")
        for d in infos:
            c = d["counts"]
            print(f"{d['slug']:<32} {c['learning_objectives']:>3} {c['sections']:>4} {c['cards']:>5} "
                  f"{c['units']:>6} {d['sizing']['n_items']:>6} {d['sizing']['minutes']:>4}")
    else:
        print(json.dumps(infos[0] if len(infos) == 1 else infos, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
