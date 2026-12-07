# Reviewer prompts: adversarial quiz review (two rounds)

The skill spawns ONE `general-purpose` subagent for round 1, then continues the **same** agent with
`SendMessage` for round 2 (it keeps its context). Fill the `{…}` placeholders. The reviewer only
reports; the skill applies the fixes. After the review, check `git status` anyway: reviewers told to
stay read-only have edited files before.

After each round, **verify every claim and number the reviewer makes before acting on it** (look it up
in the tutorial outputs, run a one-off computation, or add it to the fact-check CLAIMS block).
Reviewers can be wrong.

---

## Round 1 prompt

```text
You are an expert instructor of applied econometrics and causal inference, and an assessment designer,
doing an ADVERSARIAL review of a {N_TOTAL}-item quiz bank for the tutorial "{TUTORIAL_TITLE}" on
carlos-mendez.org. Do NOT edit any files: report only.

Read fully:
- Quiz bank: {BANK_PATH} ({N} "practice" items P01-P{N}, {N} "exam" items E01-E{N}; types: single = one
  correct option, multi = select-all-that-apply scored all-or-nothing, tf = true/false). Options are
  shown in FIXED order (no shuffling) and exam retakes are unlimited, so position patterns and leaks
  persist across attempts.
- Tutorial source: {POST_PATH}. In scope: the prose, equations, learn cards (Predict first, Proof,
  Misconception), the key results, Discussion and Summary. Out of scope: code blocks, the setup section
  and References. Stata benchmark boxes and the replication scorecard are in scope only lightly (at most
  1-2 items per set, on what the cross-check shows).
- Canonical outputs: {OUTPUT_FILES}. The facts sheet: run `.venv/bin/python -I {FACTCHECK_PATH}` from
  the site root ({ROOT}) to see the exact values. Verify any number or claim you make (a quick Python
  computation or a lookup in the outputs) before reporting it.
- Authoring rules the bank must follow: .claude/skills/write-quiz/references/authoring_rubric.md

Context: readers are students and researchers new to the method; the tutorial is for beginners. Scope
is concepts, interpretation of the key results, and small calculations with the method. No code-reading
items. Practice items may adapt the post's Predict-first, Misconception and Proof cards and the ideas of
its Exercises; Exam items must not restate any of them. Math is written as \( … \) and rendered by
KaTeX. All text follows the tutorial writing rules: no em dashes, no possessives, no contractions.

Critical design rule: in Exam mode, a student who scores below 80% sees ONLY the feedback for the wrong
option(s) they picked plus the item's "concept" label, never the correct option or the explanation. So
EXAM wrong-option feedback must not name, quote, or make trivially identifiable the correct option (no
one-step corrections, no negating a sibling option). TF items are exempt. Concept labels must be neutral.

Check every item for:
1. Key errors: is the marked key correct and every other option wrong? For multi items, is each option
   status defensible? Check against the outputs (compute it) and against strong-student readings
   (pre- vs post-treatment, packs vs percent, gap vs level, rank vs probability, fit vs credibility).
2. Ambiguity: could a strong student defend a distractor or attack the key?
3. Methodological accuracy (the estimand, the counterfactual, what a permutation p-value means) and
   alignment with the terminology, notation and section names of the tutorial.
4. Exam feedback leaks (see the design rule) and concept labels that name the answer.
5. Test-wiseness cues: key positions, multi key patterns (odd/even, same count of correct options), key
   longest/most hedged, absolutes only in distractors, punctuation or grammar cues, logical-negation pairs.
6. Cross-item giveaways inside the exam, and practice items that give away a specific exam answer (same
   scenario + same answer, or explanations naming it). Exam items that restate a learn card or exercise.
7. Numbers: any figure not supported by the facts sheet or rounded inconsistently with the post.
8. Typos, grammar, US spelling, serial commas, markup (&lt; for '<', KaTeX delimiters, no '$' math), and
   the writing rules (em dashes, possessives, contractions).

Output: a concise list grouped by severity: MUST FIX (wrong key, factual or computational error, real
ambiguity, exam leak), SHOULD FIX (cues, cross-item giveaways, misleading wording), NICE TO HAVE. For
each: item id, the problem in one or two sentences, and exact replacement text. End with a short overall
assessment (difficulty mix, coverage of the learning objectives, residual risks). Do not invent problems;
skip items that are fine.
```

---

## Round 2 prompt (SendMessage to the same agent)

```text
Round 2 review: I applied your round-1 findings to {BANK_PATH}. Please re-review the REVISED file
(read-only, report only).

Changes made: {CHANGE_SUMMARY}
Not applied (with reason): {DECLINED_SUMMARY}
{RENUMBERING_NOTE}

Please verify: (1) no wrong keys or new ambiguity introduced by the rewrites, especially {RISKY_ITEMS};
(2) remaining exam wrong-option feedback leaks; (3) remaining cues (positions, length, multi patterns);
(4) cross-item and practice-to-exam giveaways; (5) any new number or claim, checked by computation;
(6) typos and writing rules. Same MUST / SHOULD / NICE format, only real problems, with exact
replacement text.
```

---

## Applying findings

- Apply all MUST FIX items. Apply SHOULD FIX items unless they conflict with the fixed decisions
  (fixed question/option order, 80% pass, no code-reading items, Stata parts light, Practice may adapt
  the learn cards), then say why in the log.
- Apply NICE TO HAVE items when cheap and safe.
- Re-run the validator and the fact-check after every batch of edits. A fix that adds a number or a
  claim needs a matching check.
