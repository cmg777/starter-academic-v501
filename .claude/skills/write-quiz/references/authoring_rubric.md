# Authoring rubric: tutorial quizzes for carlos-mendez.org

Read this file end to end before writing a single item. The rules were earned on the author's metricsAI
book (17 chapter quizzes) and the macro102 book (21 chapter quizzes), each with two adversarial
reviews, where most of them caught a real defect. They are restated here for the tutorials of the site.
`python_sc101` (synthetic control, Proposition 99) is the pilot.

The quiz must measure **understanding of the tutorial**, not test-taking skill. A student who has not
learned the concept should not be able to pass by elimination, option length, answer position, feedback
leaks, or cross-references between items.

---

## 1. Scope

- **Source:** the tutorial `content/tutorials/<slug>/index.md` and the canonical outputs its script
  wrote (`*_results.json`, the CSV tables). Never another text: an item may use what the tutorial
  teaches, but no sentence, example or exercise is copied from a textbook or paper it cites.
- **In scope:** the learning objectives; the prose of the thematic `##` sections (what each method step
  does, what each figure and table shows); the equations; the learn cards (Predict first, Proof,
  Misconception); the key results and their interpretation; Discussion (answer, policy implications,
  limitations) and Summary.
- **Key results are in scope** (user decision 2026-12-07): the headline numbers of the tutorial
  (the ATT, the p-value, the fit, the main weights, the robustness ranges) may appear in items when
  *reading* them is the skill: what the number means, how it was computed, what it does and does not
  imply. Avoid pure recall of a decimal ("Was the ATT −18.98 or −19.29?"); test interpretation and
  computation instead.
- **Out of scope:**
  - code blocks, the setup section, library syntax, function names and arguments, and reading code
    (no code-reading items). The learning objective about a library is tested conceptually: what the
    configuration *chooses* (the treated unit, the predictors and their windows, the donor pool), not
    how it is spelled;
  - `## References`, and anything not taught in this tutorial (every item must be answerable from it);
  - **Stata parts, lightly:** the Stata benchmark boxes and the replication scorecard get at most 1–2
    items per set, on what the cross-check shows (for example that two programs agree on the donor
    weights but not on the predictor weights), never on Stata syntax or Stata-only numbers.
- **Small calculations are in scope:** a weighted average of donors, a gap, an ATT from a short gap
  path, an ATT in percent, an MSPE ratio, a rank to a permutation p-value, the smallest attainable
  p-value, with the tutorial values or a "Suppose" scenario. Every number is verified by the fact-check
  (§6).

## 2. Blueprint

- **Size:** from `inspect_tutorial.py` (`sizing.n_items`, `sizing.minutes`). Practice and Exam both have
  exactly `n_items` items. Pass mark is always 80%.
- **Topics:** allocate items in proportion to the thematic sections, the key results and the learning
  objectives. Every learning objective is assessed at least once per set. Order items to follow the
  tutorial flow (the quiz shows them in fixed order).
- **Parallel sets:** Practice mirrors the Exam topic by topic, item type by item type, but never with the
  same scenario and the same answer (see §7).
- **Type mix** (`type_mix`): ~63% `single` (4 options), ~17% `multi` (4–5 options, all-or-nothing),
  ~20% `tf`.
- **Difficulty** (`difficulty_mix`): ~15% recall (definitions, notation), ~35% understanding (explain,
  distinguish, read a figure described in words), ~50% application (compute with the method, predict the
  effect of a design change, transfer to a new scenario, spot a fallacy).
- **Grounding (user decision 2026-12-07):**
  - **Practice** may adapt the Predict-first, Misconception and Proof cards of the post (with its own
    options and feedback) and the ideas of its Exercises, plus parallel "Suppose …" scenarios. Practice
    teaches.
  - **Exam** items are new: built on the key results and the method, or on fresh "Suppose …" scenarios.
    The Exam never restates a learn card, an exercise, or a Practice item.

## 3. Stems

- One clear question. Quote the numbers and equations needed; never require a figure or table
  (the quiz is text + math only). Describe a figure in words when needed ("the gap path stays near zero
  until 1988 and then falls below every placebo …").
- Use "Suppose …" for hypothetical scenarios; never present invented numbers as real data.
- Items about the tutorial results quote the values the tutorial prints (with their units).
- For `tf`, the stem is a single declarative statement that is unambiguously true or false as worded.
  Avoid statements that are "trivially false" by an absolute nobody believes; prefer a tempting
  misconception (e.g., "the permutation p-value of 0.026 is the probability that the program had no
  effect").
- `multi` stems end with "(Select all that apply.)"; `single` stems ask for the *best* answer only when
  several options are partially right by design.

## 4. Options

- Exactly one correct option for `single`; 2+ correct for `multi`; `tf` options are exactly
  `["True", "False"]`.
- Every distractor is a **real misconception** a student could hold after reading the tutorial (fit vs.
  credibility, rank vs. probability, packs vs. percent, gap in one year vs. the average gap, pre- vs.
  post-treatment window, the ratio vs. its square root, neighbors vs. weighted donors, association vs.
  causation, a weight vs. a predictor weight …), not a joke option.
- **Every option is wrong or right for a reason the tutorial teaches.** A distractor must not be
  defensible: check it against the outputs (§6) and against strong-student readings (e.g., "the gap
  shrinks" is true in one sub-period but false on average; say which).
- **No logical-negation pairs** (option B = "not option E"): feedback on one gives away the other. The
  same applies to two-way splits with no third choice ("rises" vs. "falls" with no "unchanged" or
  "rises, then returns"): add a third, independent alternative.
- **Numeric distractors trace to a named misconception** (divided by the actual instead of the synthetic
  mean, used N − 1 donors instead of N states, used the pre-period instead of the post-period, averaged
  ratios instead of computing the ratio of averages, forgot to square …). No number that no plausible
  error produces.
- **No complement of the key** (76% when the key is 24%) and **no second option with the key number**
  unless the item is fully crossed (two values × two interpretations); otherwise wrong-option feedback on
  the twin gives the key away.
- **Strengthening a stem can kill a distractor:** adding "on average" can make "only in 2000" a free
  elimination. Re-read every option after editing a stem.
- **Exact-vs-approximate items need a near distractor**, not only far-off scaling errors.
- **No distractor may contradict the item own stem** (an option saying "California is not in the donor
  pool" is free to eliminate when the stem says it is the treated state).

## 5. Cue control (the validator warns on most of these: fix, do not ignore)

- **Key positions:** single-answer keys spread evenly across A–D; T/F answers split ~50/50; multi keys
  vary in pattern (never all odd/even positions, never always "A, C") and in the number of correct options.
- **Multi option counts:** vary the number of *wrong* options too. If every 4-option item has 2 keys and
  every 5-option item has 3, the option count tells students how many boxes to tick.
- **Key sequence:** do **not** rotate keys through A–D in blocks (every run of four a permutation of
  A–D lets students rule out the previous letter). About 1 in 4 consecutive single items should share a
  key letter, with no run of 3+. Plan the sequence, then check with the validator.
- **Hedges in T/F:** if every True statement is hedged ("about", "tends to") and every False one is
  absolute ("always", "never"), the wording predicts the answer. Mix them, and plan T/F flips together:
  flipping one item to fix a cue can force a second flip to keep the split.
- **Length, both ways:** aim for the key being the longest option in roughly 20–40% of wordy items.
  Padding distractors until the key is *never* longest is a cue too ("avoid the longest" works). In
  multis, the correct options must not all be longer than the wrong ones, and 4-option multis must not
  all have exactly 2 keys.
- **Hedges and absolutes:** do not put "about / tends / may" only on the key and "always / exactly /
  never / guarantees / only" only on distractors.
- **Grammar and punctuation:** all options in an item share sentence form and end punctuation.
- **Echo:** the key must not repeat the stem wording while distractors do not.
- **Concept labels** (`concept`, shown to failing students) are neutral topic names with a section
  reference, never the answer and never the property under test. Good: "The permutation p-value
  (Section 8.3)". Bad: "A p-value is not a probability of no effect (Section 8.3)".
- **Validator HINT lines** (`build_quiz.py`, "leak hints") flag likely one-step-correction feedback, a
  computed key value printed in another exam item, and practice keys worded like exam keys. They are
  heuristics: read every one, fix it or note why it is a false positive.

## 6. Numbers and claims

- Every number comes from the **facts sheet** (`checks/<slug>_factcheck.py`), which reads the canonical
  outputs of the tutorial, and is rounded **from the exact value** in the precision the item shows. A
  number quoted from the tutorial must also match what the post prints (`post_has()`).
- When an item uses a rounded value the post prints (e.g., "an ATT of −18.98 packs"), compute the
  options from that rounded value and check them in the facts sheet; a product of rounded shown factors
  must equal the shown result, or show the factor symbolically.
- **Every qualitative claim** an item relies on (an ordering, "ranks first", "the gap is negative in
  every post-treatment year", "the p-value cannot fall below 1/N", "the donor weights sum to one") is
  asserted in the fact-check CLAIMS block, from the outputs or numerically. Tutorial prose is *not*
  evidence: prose can be loose.
- **Approximations:** phrase approximate values as "about" or "closest to", and check that the exact
  value is nearest to the key, not to a distractor.
- **Percent vs. percentage points vs. units of the outcome:** say which; check every reading against the
  options.
- **Hypothetical scenarios must be internally consistent:** weights in [0, 1] that sum to one when the
  method requires it, a post-period longer than zero, ranks between 1 and N, ratios that follow from the
  MSPEs given.
- **Coincidental collisions leak too:** a key value that equals another exam item printed number is a
  leak even if the meanings differ; rescale the scenario.
- **A key that contradicts the tutorial prose** (even when the outputs back it) must be checkable from
  the stem; otherwise choose another key and report the prose sentence (index.md line) as a
  contradiction. Never edit the tutorial to suit the quiz.
- **Constants from the outputs** (the ATT, the RMSE, the weights, the ranks) go in the labeled TUTORIAL
  OUTPUTS block with the post section where they appear.

## 7. Independence

- **Within the exam:** no item may answer another. Check that no stem, option, feedback, or explanation
  states a fact another exam item tests (e.g., one item option stating that the p-value equals the rank
  over the number of states while another asks students to compute it). Students navigate freely
  between exam items.
- **Practice → Exam:** practice may teach the same concept, but never the same scenario with the same
  answer, the same distractor set in the same roles, or explanations that name an exam item answer.
  Mirror rather than clone (practice uses 25 states where the exam uses 39).
- **Computed values leak:** a number an item asks students to compute must not be printed in any other
  exam stem or option. Watch derivable values too: printing the ATT and the mean synthetic sales in
  different stems lets students recover the ATT in percent.
- **Options teach rules:** an option or a true T/F statement must not state a rule that another exam
  item tests ("a badly fitted placebo can produce a large ratio by chance" answers a cut(2) item).
- **Practice feedback and explanations** must not state an exam item answer, even in a different
  scenario. The line: practice *may* teach the general rule an exam item applies; it must not contain
  the specific proposition an exam option or T/F statement tests, or reuse an exam item distractors in
  the same roles.
- **One rule, one exam item:** when several sections teach the same rule, assign it to one exam item in
  the blueprint and test other angles elsewhere.
- **Words imply answers:** "survives" implies robustness; "only" implies a restriction. Read every stem
  against its neighbors.
- **Stems leak too:** an exam stem that states a fact (e.g., "California ranks first among 39 states")
  can rule out options in another exam item. Read every exam stem against every other exam item.

## 8. Feedback and explanations

Every option has its own `feedback`; every item has an `explanation` ("Key idea").

- **Correct-option feedback:** "Correct. …" plus why.
- **Practice wrong-option feedback:** may teach directly (the key is shown anyway).
- **Exam wrong-option feedback is shown to failing students *without* the key.** It must:
  - explain why *that* choice fails or point to the concept/section to revisit;
  - **never** state the correct value or option, quote the key, give the one-step correction ("you
    divided by the wrong mean", "use 39, not 38"), or negate a sibling option;
  - TF items are exempt (the leak is accepted), but still prefer "revisit Section X";
  - **fully crossed items** (two dimensions × two values): give every wrong option the *same* neutral
    feedback;
  - avoid one-step corrections such as "Check the denominator", "Check which window", "Check the sign",
    "Check the last step".
  - Good: "Revisit how the ranking of MSPE ratios turns into a p-value (Section 8.3)." Bad: "You divided
    by 38 instead of 39."
- **Explanation (Key idea):** 1–3 sentences, cites the section, may state the answer and the worked
  computation (shown only with the full key).

## 9. Causal-inference wording

Use the terminology and notation of the tutorial as it writes them, and keep the distinctions sharp:

- **the estimand:** state it (the ATT for the treated unit) and distinguish it from an average effect
  over all units; the **counterfactual** is unobserved and estimated, not measured;
- **observational vs. randomized:** synthetic control and difference-in-differences are observational
  designs; credibility rests on fit, design and robustness, not on randomization;
- **the permutation p-value** is a rank among placebos (rank / number of units), with a floor of 1/N; it
  is not the probability that the effect is zero or that the hypothesis is true;
- **packs vs. percent vs. percentage points**, **a gap in one year vs. the average gap (ATT)**, **levels
  vs. gaps**, **per capita vs. total**;
- **pre-treatment fit** is necessary but not sufficient: a close fit does not certify the counterfactual,
  and more donors or negative weights can buy fit by extrapolation;
- **placebo logic:** in-space placebos reassign treatment to donors; in-time placebos move the start
  date; leave-one-out drops donors; each tests a different threat;
- **weights:** donor weights (W) are non-negative and sum to one in the classic method; predictor
  weights (V) set the importance of each predictor and need not be identified;
- association in data is not causation; a robustness check that "passes" does not prove the effect.

## 10. Style and markup

- **Tutorial writing rules** (the validator rejects violations): no em dashes (—), no possessives
  (`California's`, `states'`: write "the sales of California"), no contractions. Use "we"/"you" voice
  sparingly in stems; options are plain statements.
- US spelling; **serial (Oxford) comma**.
- `$` is **currency only**. Math uses KaTeX delimiters `\( … \)` (inline) and `\[ … \]` (display); in
  JSON, backslashes are doubled: `"\\( \\hat Y_{1t} = \\sum_j w_j Y_{jt} \\)"`. The `$…$` math of the
  post must be rewritten with these delimiters.
- Allowed inline HTML: `<b> <i> <sub> <sup> <br> <code>`. A literal less-than sign is `&lt;`. Use
  `<code>` only for a term the post itself formats as code (e.g., cut(2)), never to test syntax.
- Plain Unicode is fine for simple symbols (×, −, ≈, ÷, ∆). Within one item, write a symbol either in
  KaTeX or in Unicode, not both. Use the minus sign (−) for negative numbers, as the post does.
- Never put `<script` anywhere (the validator rejects it).
