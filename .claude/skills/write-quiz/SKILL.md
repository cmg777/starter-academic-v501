---
name: write-quiz
description: Write, check and publish the interactive self-assessment quiz of a tutorial on carlos-mendez.org (content/tutorials/<slug>). It reads the tutorial index.md and its canonical outputs (*_results.json, CSVs), sizes the quiz with a content-unit formula (learning objectives + thematic sections + learn cards → 20–30 questions per set, 1.5 min each, pass at 80%), and writes a Practice set (may adapt the Predict-first, Misconception and Proof cards and the Exercises) and a separate Exam set (new items on the method and the key results) of single-answer, select-all and true/false questions with feedback on every option. Scope is concepts, interpretation of the key results and small calculations; no code-reading items; Stata parts only lightly. Every number and claim is verified by a fact-check script, two adversarial reviewer rounds run, a validator checks cues, leaks and the writing rules, and the page quiz/index.html (site palette, dark only, countdown, Exam certificate at 80%, key hidden below 80%, print-to-PDF, Google Translate globe, and the built-in focus sounds player with eight sounds) passes Playwright browser tests. It adds a "Quiz" button to the tutorial front matter, a call-to-action in the post and a README line, then builds, commits, pushes and checks the live page. Use when the user asks to write, build, regenerate or publish the quiz of a tutorial, e.g. "/write-quiz python_sc101", optionally with --force.
argument-hint: "<slug[,slug]> [--force]"
---

# write-quiz

For each selected tutorial, this skill builds a quiz page that readers use in any browser, with no AI:
they enter their name and choose **Practice** (instant feedback on every option after each question) or
**Exam** (feedback after submitting; the full key and a printable certificate only at 80% or more,
otherwise a key-free review and a printable report), under a countdown. The page is
`content/tutorials/<slug>/quiz/index.html`, published at `https://carlos-mendez.org/tutorials/<slug>/quiz/`.

The work is split the same way for every tutorial:
- **The scripts** do the mechanical steps: sizing, validation and cue/leak/style checks, building the
  page, browser tests, and the links.
- **The model** does the judgment steps: the blueprint, the items, the fact-check, applying the reviews,
  the call-to-action paragraph, and looking at the screenshots.

The rules for items are in [references/authoring_rubric.md](references/authoring_rubric.md). Follow them
exactly: they were earned on 38 book quizzes (metricsAI and macro102), mostly by a reviewer catching a
real defect.

## Fixed facts
- **Input:** `content/tutorials/<slug>/index.md` and the outputs its script wrote (`*_results.json`,
  CSV tables). Read-only, except the links that step 9 adds.
- **Outputs:**
  - `banks/<slug>.json` (this skill folder): the question bank, Practice + Exam;
  - `checks/<slug>_factcheck.py`: reads the tutorial outputs and checks every number and claim in the
    bank (exit 0 = all pass);
  - `logs/<slug>_YYYYMMDD.md`: the run log (blueprint, reviews, tests, contradictions);
  - `content/tutorials/<slug>/quiz/index.html` (generated, never edited by hand);
  - the "Quiz" button in the front-matter `links:`, a call-to-action paragraph in the post, and a
    "Quiz" line in the bundle `README.md`.
- **Python:** `.venv/bin/python -I`, run from the site root. `S=.claude/skills/write-quiz/scripts`.
  The `.venv` is managed by uv: install Playwright with
  `uv pip install --python .venv/bin/python playwright`. The Chromium builds are in
  `~/Library/Caches/ms-playwright` (`.venv/bin/python -m playwright install chromium` if a version is
  missing).
- **Engine:** `assets/_template.html` and `scripts/build_quiz.py` come from the metricsAI and macro102
  books. The behavior is unchanged: modes, timer, 80% pass, fixed order, certificate and report PDFs,
  and the translate globe. The look is the site's:
  - the site tokens (bg `#050a12`, panel `#0a121d`, ink `#edf2f6`, muted `#9baaba`, line `#22303e`,
    blue `#88b9de`, gold `#e9c184`), dark only like the site (no toggle), system font stack;
  - a header with "carlos-mendez.org · Tutorial quiz", the links "Back to the tutorial" (`../`) and
    "All tutorials" (`/tutorials/`), and the site copyright footer;
  - the certificate and report name the tutorial and the issuer "Carlos Mendez · carlos-mendez.org";
  - **Focus sounds player: included in every quiz by default** (see the section "Focus sounds player"
    below). Readers choose one of eight sounds, a pulse and a volume during Practice and Exam.

  Engine bugs found while testing are fixed in the template, after which every existing quiz is rebuilt
  and retested.
- **Hugo and caching:** the page is a bundle resource like `web_app/index.html` and `slides/index.html`.
  It starts with `<!doctype html>` (Hugo parses `.html` resources; never start with `<!--`). The
  `/webapps/` catalog lists only `web_app/index.html`, so the quiz is not listed there. Its name has no
  content hash, so Netlify revalidates it on every visit (see the CLAUDE.md gotcha on caching).
- **Decisions agreed with the user (2026-12-07):**
  - **What is tested:** concepts, the interpretation of the key results, and small calculations with
    the method, each checked by the fact-check. No code-reading items; a library learning objective is
    tested conceptually. Stata benchmark boxes and the replication scorecard: at most 1–2 items per set.
  - **Size:** units = learning objectives + thematic `##` sections + learn cards (Predict first, Proof,
    Misconception), rounded up to a multiple of 5 and clamped to 20–30 items per set; 1.5 minutes per
    item, rounded up to 5; pass at 80% (`inspect_tutorial.py`; take its numbers as they are).
  - **Two sets:** Practice and Exam, parallel by topic and type. Practice may adapt the learn cards and
    the ideas of the Exercises; Exam items are new.
  - **Language:** English, with the Google Translate globe (Spanish, Japanese). Tutorials are
    English-only; the ES/JA tutorial cards link to the English post, so nothing is translated.
  - **Writing rules:** no em dashes, possessives or contractions in any visible text (the validator
    enforces them).
  - **Links:** front-matter button "Quiz" (`clipboard-check`, after "Web app"), a call-to-action
    paragraph at the end of the summary section, and a README line. No Colab badge.
  - **Sources** stay in the skill folder; only the page is published.
  - **Running:** an existing bank is kept unless `--force` is given. A run ends with commit, push, and a
    check of the live page.

## Workflow (per tutorial, in order; several tutorials run one after another)

### 0. Pre-flight
- Parse the selection (`python_sc101`, `a,b`, `--force`); every slug must have `index.md`.
- `git status`: note unrelated pending work and never stage it.
- If `banks/<slug>.json` exists and `--force` was not given, skip the tutorial and report "kept".
- Read the three references end to end: [authoring_rubric.md](references/authoring_rubric.md),
  [bank_schema.md](references/bank_schema.md) and [review_prompt.md](references/review_prompt.md).
  Skim 6–8 items of each type in `banks/python_sc101.json` (the pilot) as the quality bar.

### 1. Inspect and size
Run `.venv/bin/python -I $S/inspect_tutorial.py <slug>`. It prints:
- the title, the excluded ranges (setup, References, code cells), and the sizing (`n_items`, `minutes`);
- `type_mix` and `difficulty_mix`;
- the learning objectives, the thematic sections, the learn cards and the exercises with their lines,
  and the Stata-only blocks ("light").

If a heading does not match the inspector patterns (a section that should not count, or a missed
learning objective list), say so in the log and keep the printed sizing unless it is clearly wrong.

### 2. Read the tutorial and write the fact-check
1. Read the in-scope part of `index.md` in full (prose, equations, learn cards, figure descriptions,
   Discussion, Summary, Exercises and their solution numbers). Note the terminology, notation and
   section names for the `concept` labels.
2. Copy `scripts/factcheck_template.py` to `checks/<slug>_factcheck.py` and set `SLUG`.
   - **Block 0:** load the canonical outputs (`*_results.json`, CSVs), with the post section of each.
   - **Block 1:** the method as small functions, with the exact values printed.
   - **Blocks 2–3 (CHECKS, CLAIMS):** fill them as the items are written; `post_has()` confirms the
     post prints the same rounded number.
3. Run it to get the facts sheet. Never trust a number the post prints without tracing it to the
   outputs. Record any post sentence the outputs contradict, for the report.

### 3. Blueprint (into the log, before any item)
| # | Topic (section / key result / learning objective) | Practice items | Exam items | Types | Difficulty |
|---|---|---|---|---|---|

- Totals equal `n_items` per set; type counts equal `type_mix`; difficulty ≈ `difficulty_mix`.
- Every learning objective is assessed at least once per set; order follows the tutorial.
- Practice and Exam are parallel by topic and type. Exam items are built on the method and the key
  results; Practice items on parallel scenarios and the learn cards.
- Plan the key positions up front:
  - single-answer keys balanced A–D but not cycled in blocks (about 1 in 4 consecutive single items share
    a letter, no run of 3+);
  - T/F split ~50/50;
  - multi keys with varied patterns and numbers of correct and wrong options.

### 4. Write the bank
Write `banks/<slug>.json` per the schema and the rubric.
- **Meta:** `slug`, `tutorial_title` (the front-matter title, from `inspect_tutorial.py`), `minutes`,
  `pass_pct` 80 and `n_items`; then `practice` and `exam`.
- **Every item:** a neutral `concept` label with its section reference, the stem, the options in their
  planned order, feedback for every option (exam wrong-option feedback never leaks the key), and a
  Key-idea `explanation`.
- **As you write:** add a CHECKS line for every number in the bank, including distractor arithmetic, and
  a CLAIMS line for every claim.
- **Then:** `.venv/bin/python -I $S/format_bank.py <slug>` (house layout + sequential ids).

### 5. Validate
```bash
.venv/bin/python -I $S/build_quiz.py <slug> --check                          # 0 errors
.venv/bin/python -I .claude/skills/write-quiz/checks/<slug>_factcheck.py      # exit 0
```
- Fix every error, including the writing rules (em dash, possessive, contraction) and a literal
  backslash before a quote (a raw-string slip that shows on the page).
- The **strict collision** HINTs ("key number N is printed in Exx") cover numeric keys, whole numbers ≥ 3
  and "x percent" vs. "0.0x". Fix any that could cue the key; log the rest as different quantities.
- Resolve every `WARN`, or justify it in the log as a deliberate exception.
- Read every `HINT` and fix it, or note why it is a false positive.
- Check the fact-check "numbers quoted in the bank" list: each must trace to a check or be
  self-evident (item counts, years, section numbers, exponents in formulas).

### 6. Adversarial review, round 1
Spawn one `general-purpose` subagent with the **Round 1 prompt** of
[references/review_prompt.md](references/review_prompt.md), placeholders filled. When it reports:
1. Verify every number and claim it makes before acting on it (add CLAIMS checks as needed).
2. Apply all MUST FIX. Apply SHOULD FIX unless it conflicts with the decisions above. Apply cheap NICE TO
   HAVE. Keep a list of what changed, what was declined (and why), and which items became risky.
3. Run `format_bank.py <slug>`, then re-run step 5. Check `git status`: the reviewer must not have
   edited anything.

### 7. Adversarial review, round 2
Continue the **same** reviewer with `SendMessage` and the **Round 2 prompt** (change summary, declined
items, renumbering, risky items). Verify, apply, format, and re-run step 5. Both rounds always run, even
if round 1 is clean.

### 8. Build and browser-test
```bash
.venv/bin/python -I $S/build_quiz.py <slug>
.venv/bin/python -I $S/test_quiz.py <slug> --out <scratchpad>/quiz_tests/<slug>
```
- Every check must pass (exit 0), with no console errors.
- Then **look** at the outputs (Read the PNGs): `welcome_dark_1280.png`, `welcome_dark_375.png`,
  `focus_panel_dark_375.png`, `focus_bar_dark_1280.png`,
  `practice_feedback_dark_1280.png`, `fail_review_dark_1280.png` (no key visible in missed items),
  `exam_question_dark_375.png`, `certificate_render-1.png`, `report_render-1.png`, and `math_*.png`
  (formulas typeset, nothing clipped).
- Fix and re-run, at most 3 loops. If it still fails, stop and report the failures honestly.

### 9. Link, build the site, commit, push
- **Call-to-action:** write one short paragraph by hand at the end of the summary section (before
  Exercises), in the tutorial writing style, that links `quiz/index.html` and says what the two modes
  do. Example: "**Test your understanding.** The [tutorial quiz](quiz/index.html) has a Practice set
  with feedback on every answer and a timed Exam with a certificate at 80 percent."
- **Links:** `.venv/bin/python -I $S/link_quiz.py <slug>` adds the front-matter button and the README
  line, and fails if the call-to-action is missing. `--check` previews; `--remove` unlinks.
- **Site checks:**
  - `"$H" --gc --minify --buildFuture` (Hugo 0.111.3) builds cleanly, and
    `public/tutorials/<slug>/quiz/index.html` exists;
  - `python3 scripts/audit-site.py` reports no new problem;
  - `git ls-files -ci --exclude-standard` returns nothing.
- **Commits** (only this run's files; other sessions' pending edits stay unstaged):
  - skill folder: `banks/<slug>.json`, `checks/<slug>_factcheck.py`, `logs/<slug>_*.md` and any changed
    skill files. Message: `write-quiz: <slug> bank, fact-check and log`.
  - tutorial: `quiz/index.html`, `index.md`, `README.md`. Message:
    `Add the <slug> quiz: <n> + <n> questions, Practice and Exam`.
  - Every commit message ends with the session attribution lines. Never force-push.
- **Publish:** push to `master` (Netlify deploys). Poll `https://carlos-mendez.org/tutorials/<slug>/quiz/`
  until it returns 200 and the tutorial page shows the Quiz button; open the quiz in Chrome at 1280 px
  and at phone width.

### 10. Log and report
Write `logs/<slug>_YYYYMMDD.md` with:
- sizing and the blueprint;
- type mix and key balance;
- the fact-check result;
- the review findings fixed and declined;
- the test result;
- contradictions with the tutorial prose;
- next steps.

Then print:

```text
✅ Quiz written: <slug> (<tutorial title>)
   Size: <n> + <n> questions, <m>-minute countdown, pass 80%   (units <u>: lo <g>, sec <s>, cards <c>)
   Types per set: single <a> / multi <b> / tf <c>   |  keys A<.>B<.>C<.>D<.>  T/F <t>/<f>
   Fact-check: <x>/<x> checks   |  Validator: 0 errors, <w> warnings, <h> hints (all reviewed)
   Review: round 1 <M> must / <S> should fixed; round 2 <M2> / <S2>   (declined: <d>, see log)
   Browser tests: <p>/<p> passed (screenshots: <scratchpad>/quiz_tests/<slug>/)
   ⚠ Tutorial prose vs. outputs: <none | short description + index.md line>
   Live: https://carlos-mendez.org/tutorials/<slug>/quiz/   (button, call-to-action, README linked)
```

## Pedagogical contract (summary; the rubric is authoritative)
1. **Measures understanding, not test-wiseness:** no position, length, hedge, punctuation, negation-pair
   or cross-item cues; multi keys vary.
2. **Below 80%, the key stays hidden:** exam wrong-option feedback teaches without revealing.
3. **Every number and claim is verified** by the fact-check, rounded from exact values in the outputs.
4. **Practice teaches; it never hands over exam answers.**
5. **Application-heavy:** half the items ask students to use or interpret the method.

## Reference files
- [references/authoring_rubric.md](references/authoring_rubric.md): item-writing, cue and leak rules
- [references/bank_schema.md](references/bank_schema.md): bank JSON contract, markup, KaTeX, house layout
- [references/review_prompt.md](references/review_prompt.md): round 1 / round 2 reviewer prompts
- `scripts/quizcommon.py`: paths and tutorial metadata
- `scripts/inspect_tutorial.py`: scope, units, sizing, mixes (`--table` for an overview)
- `scripts/factcheck_template.py`: skeleton for `checks/<slug>_factcheck.py`
- `scripts/format_bank.py`: house layout + sequential ids
- `scripts/build_quiz.py`: validator (schema, markup, writing rules), cue warnings, leak hints, builder
  (`--check` to validate only)
- `scripts/test_quiz.py`: Playwright end-to-end tests + screenshots/PDFs
- `scripts/link_quiz.py`: front-matter button + README line + call-to-action check (`--check`, `--remove`)
- `assets/_template.html`: the quiz engine. Text it renders after load must call `retranslate()`;
  anything that must stay English (math, names, certificate) gets `class="notranslate" translate="no"`.

## Focus sounds player (always included)

Every quiz page this skill builds includes the focus sounds player. It is part of the engine
(`assets/_template.html`), so a new quiz needs no extra step, and it is not optional per tutorial.

- **No audio files.** The browser synthesizes every sound live with the Web Audio API, so there is
  nothing to download, host or license, and nothing can go missing from a tutorial bundle.
- **Reader choices:** a headphones button in the header and in the sticky quiz bar opens one panel with
  Play/Pause, eight sounds, a pulse and a volume slider. The player is silent until the reader presses
  Play, and the settings are not stored.

| Group | Sounds (`data-style`) |
|---|---|
| Ambient | **Glass bells** (`bells`, the default), Ambient piano (`piano`) |
| With a beat | Lo-fi beats (`lofi`), Synth arpeggio (`arp`), Kalimba (`kalimba`) |
| Nature | Ocean waves (`ocean`), Fireplace (`fire`), Rain (`rain`) |

- **Pulse:** Off (the default), Low, Medium and High set the amplitude-modulation depth to 0, 0.2, 0.4
  and 0.65. The rate is 32nd notes of the tempo for the sounds with a beat, 12 Hz for the ambient
  sounds and 10 Hz for nature.
- **Engine:** the sound library (`FocusStyles`) builds each style as a kit with its own reverb and echo.
  Notes are scheduled 3 seconds ahead on the audio clock. Each style is calibrated to about −20 dBFS
  RMS before the master gain, which is about −26 dBFS at the default volume of 40 percent.
- **Behavior:** the sound fades out over 4 seconds when a quiz ends (submit, finish or time out). Keys
  pressed inside the panel never drive the quiz. The wording stays neutral, with no health or
  performance claims. `window.quizFocus.state()` is the test hook.
- **Guard:** `build_quiz.py` refuses to write a page whose player is missing or incomplete. It checks
  the buttons, panel, volume, sound library and fade-out hook, the eight sounds in this order, the
  Glass bells default and the pulse default of Off (`check_focus_player`, `FOCUS_STYLES`).
  `test_quiz.py` then plays all eight sounds in a real browser.
- **Changing the sounds** (the user chose these from an audition of nine on 2026-12-07):
  1. Edit `FocusStyles` and the panel buttons in the template.
  2. Update `FOCUS_STYLES` and `FOCUS_DEFAULT_STYLE` in `build_quiz.py`, and the rates in `test_quiz.py`.
  3. Rebuild and re-test every published quiz, so all tutorials keep the same player:

     ```bash
     for d in content/tutorials/*/quiz; do
       slug=$(basename "$(dirname "$d")")
       .venv/bin/python -I $S/build_quiz.py "$slug" &&
       .venv/bin/python -I $S/test_quiz.py "$slug" --out <scratchpad>/quiz_tests/"$slug"
     done
     ```

## Acceptance tests
- `inspect_tutorial.py python_sc101` gives 30 items and 45 minutes (units 29: 6 + 11 + 12).
- A deliberately broken bank (bad `n_items`, `$\beta$`, unbalanced `\(`, bare `<`, an em dash, a
  possessive, a contraction) fails `build_quiz.py --check`.
- For the pilot (python_sc101): `build_quiz.py python_sc101 --check` → 0 errors;
  `checks/python_sc101_factcheck.py` → all pass; `test_quiz.py python_sc101` → all pass.
- A template without the focus sounds player, or with a sound removed or other defaults, fails
  `build_quiz.py` (focus sounds player errors).
- A run changes no other files.

## Version
- **Version:** 3.3 (site tutorials, 2026-12-07; 3.1 adds focus sounds; 3.2 makes the eight-sound player a required part of every quiz; 3.3: `inspect_tutorial.py` reads numbered learning-objective lists and skips "Key concepts at a glance")
- **History:** metricsAI write-quiz v1.0 (2026-10-15) → macro102 v2.1 (2026-11-18, 21 chapters) →
  carlos-mendez.org tutorials v3.0 (pilot: python_sc101)
