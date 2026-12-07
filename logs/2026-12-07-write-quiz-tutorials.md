# Tutorial quizzes: the write-quiz skill, adapted from macro102, and the python_sc101 quiz

The `write-quiz` skill came from the macro102 book (v2.1). It is now a site skill for tutorials (v3.0), and its first quiz is published for `python_sc101`.

## Decisions (with the user)

**What the quiz tests:**
- concepts, interpretation of the key results, and small calculations;
- no code-reading items;
- Stata material only lightly (1–2 items per set).

**Format:**
- Practice + Exam: Practice gives instant feedback; the Exam has a countdown, a pass mark of 80%, and keeps the key hidden below 80%.
- A printable certificate and report.
- 20–30 questions per set, sized by learning objectives + thematic sections + learn cards, at 1.5 minutes per question.

**Grounding:** Practice may adapt the Predict-first, Misconception and Proof cards and the Exercises; Exam items are all new.

**Look and language:**
- The site palette, dark only, with "Back to the tutorial" and "All tutorials" links.
- English, plus the Google Translate globe (ES, JA).
- Certificate issuer: "Carlos Mendez · carlos-mendez.org".

**Files and links:**
- The page is `content/tutorials/<slug>/quiz/index.html`.
- It is linked from a front-matter "Quiz" button, a call-to-action paragraph at the end of the summary section, and a line in the bundle `README.md`.
- The bank, fact-check and run log stay in `.claude/skills/write-quiz/`, so Hugo never publishes them.

## Skill changes

**Removed:**
- the 21 macro102 chapter banks, their fact-checks and their rollout logs (the originals stay in the macro102 repo);
- every dependency on write-notebook, write-data-apps and the hub.

**New:**
- `quizcommon.py` handles slugs and site paths.
- `inspect_tutorial.py` handles sizing.
- `link_quiz.py` adds the button and the README line, and checks that the post links the quiz.

**Validator (`build_quiz.py`):**
- enforces the tutorial writing rules: no em dash, possessive or contraction in any visible text;
- checks the slug and the front-matter title;
- requires the page to start with `<!doctype html>`.

**Engine (`_template.html`):** site tokens, a system font stack, no theme toggle, the tutorial wording and the issuer line, and the site copyright footer.

**Tests (`test_quiz.py`):**
- dark only even when the OS prefers light;
- the navigation links and the header;
- no em dash in the interface;
- the certificate names the tutorial and the issuer.

**References:** the rubric is rewritten for causal-inference tutorials, with §9 on causal-inference wording. The schema and the reviewer prompts are adapted.

**Tooling:** Playwright 1.61.0 is installed in the uv-managed `.venv` (`uv pip install --python .venv/bin/python playwright==1.61.0`). That version matches the Chromium builds already cached in `~/Library/Caches/ms-playwright`.

## python_sc101 quiz

- **Size:** 30 + 30 questions and a 45-minute countdown.
- **Fact-check:** 88/88. Every number is read from `sc101_results.json` and the CSVs.
- **Validator:** 0 errors, 0 warnings, and 4 reviewed hints.
- **Reviews:** two adversarial rounds, with no wrong keys found. Round 1 found 9 exam feedback leaks plus several practice-to-exam giveaways and cues; round 2 found 3 remaining leaks. All are fixed, and the run log has the details: `.claude/skills/write-quiz/logs/python_sc101_20261207.md`.
- **Browser tests:** 77/77, with screenshots reviewed.
- **Site checks:**
  - the Hugo build is clean;
  - the quiz is published byte-identical;
  - `/webapps/` does not list it;
  - `audit-site.py` reports the same 6 pre-existing `python_dynamic_panel` problems;
  - i18n parity reports 0 missing.
- **Caching:** the page has no content hash in its name, so Netlify revalidates it on every visit (see the CLAUDE.md caching gotcha). Edits reach returning visitors at once.

## Follow-up: focus sounds (same day)

The user asked for optional brain.fm-style background music during Practice and Exam.

**Decisions (with the user):**
- audio generated in the browser, in the shared engine so every quiz gets it;
- three styles (Focus, Calm, Noise), pulse intensity, and volume;
- off by default, and settings are not stored;
- neutral wording: no health or performance claims;
- the sound fades out when a quiz ends;
- publish directly.

**Design (`assets/_template.html`):**
- The Web Audio chain is source → pulse (amplitude modulation) → master (volume and fades) → compressor.
- **Focus:** four detuned triangle voices plus a sine bass. The chords glide every 9 s through Am7, Fmaj7, C and G, under a lowpass filter that sweeps slowly. Pulse: 14 Hz.
- **Calm:** sine voices on a darker progression that changes every 14 s. Pulse: 8 Hz.
- **Noise:** looped brown noise with a band-passed rain layer that drifts slowly. Pulse: 10 Hz.
- **Background tabs:** chord changes are scheduled ten minutes ahead on the audio clock and refilled every minute, so they continue in a background tab.
- **Controls:** a headphones button in the header and another in the sticky quiz bar open one panel, which is clamped inside the viewport. Escape or an outside click closes it, and keys pressed inside it never answer or move the quiz.
- **End of a quiz:** `finish()` calls `window.quizFocus.quizEnded()`, which runs a 4-second fade. The graph is then torn down and the audio context is suspended.
- **Unsupported browsers:** without Web Audio, the buttons stay hidden.

**Levels:** measured with an analyser on the output.
- About −26 dBFS RMS at the default volume of 40 percent, and −19 dBFS at 100 percent.
- Peaks stay below 0.5, so nothing clips.
- The pulse visibly deepens from Low to High in every style.

**Tests:** `test_quiz.py` adds 21 focus checks; all 98 pass. The new viewport check found the panel 17 px off-screen at 375 px; that is fixed.

## Follow-up: new focus sounds (same day)

The user did not like the first three sounds (Focus, Calm, Noise) and asked for others to choose from.

**Audition:** a local page offered nine new sounds, all synthesized in the browser, plus the pulse at Off, Low, Medium and High.

**Chosen:**
- with a beat: Lo-fi beats, Synth arpeggio, Kalimba groove;
- ambient: Glass bells (the default) and Ambient piano;
- nature: Ocean waves, Fireplace, Rain on a window.

Deep drone was not chosen. The pulse stays, Off by default.

**Design (`assets/_template.html`):**
- A sound library (`FocusStyles`) builds each style as a kit: its own bus, a reverb made from a darkening noise impulse, and a ping-pong echo where needed.
- Instruments: FM electric piano, a soft additive piano, FM glass bells, kalimba, a synth pluck, saw pads, a sine bass and synthesized drums. Nature sounds use seamless noise loops and scheduled events (waves, crackles, drops).
- Notes are scheduled 3 seconds ahead on the audio clock and refilled every 250 ms.
- The panel shows the eight sounds in a two-column grid and keeps itself inside the viewport, in width and in height.

**Levels:** each style was rendered offline for 24 seconds and calibrated to about −20 dBFS RMS before the master gain, with peaks below 0.8 and no invalid samples.

**Tests:** `test_quiz.py` checks the defaults (Glass bells, pulse Off), plays all eight sounds, turns the pulse on and off, and checks that the panel fits the viewport height. All 107 checks pass.

## Follow-up: the player is required in every quiz (same day)

The user asked that every generated quiz include the audio player and its sound choices by default.

- The player was already part of the shared engine. It is now also enforced: `build_quiz.py` has a `check_focus_player` guard and refuses to write a page whose player is missing, lacks one of the eight sounds, or has other defaults (Glass bells, pulse Off).
- `SKILL.md` (v3.2) has a "Focus sounds player (always included)" section: no audio files, the reader choices, the guard, and how to change the sounds and rebuild every published quiz.
- **Checks:** the real template passes the guard, and broken copies fail it with clear messages. The rebuilt python_sc101 page is byte-identical to the published one.

## Follow-up: python_panel_intro prose fix (same day)

The panel_intro quiz fact-check found that Section 15 said the cross-sectional standard errors are "2.6 to 3.5 times smaller" than the within ones. The table gives 2.26 (CRE 0.0703 against Between 0.0311) to 3.52 (FE 0.0812 against POLS 0.0231), so the text now reads "2.3 to 3.5 times smaller" in `index.md`, `notebook.ipynb`, `references/tutorial.qmd` (with `python_panel_intro.zip` rebuilt by `build_bundle.sh`) and the AhaSlides sources. The presenter note of the live AhaSlides slide 161235772 was updated the same way.
