# Quiz bank schema: `.claude/skills/write-quiz/banks/<slug>.json`

The bank is the single source of truth for a tutorial quiz. `scripts/build_quiz.py` validates it and
inlines it (base64) into `assets/_template.html` to produce `content/tutorials/<slug>/quiz/index.html`.
Banks, fact-checks and logs stay in the skill folder (outside `content/`, so Hugo never publishes them);
only the built page is published. It embeds the bank, so nothing in the bank is secret from a determined
reader.

## Top level

```json
{
  "meta": {
    "slug": "python_sc101",
    "tutorial_title": "Introduction to the Synthetic Control Method in Python with mlsynth",
    "minutes": 45,
    "pass_pct": 80,
    "n_items": 30
  },
  "practice": [ /* exactly n_items items, ids P01… */ ],
  "exam":     [ /* exactly n_items items, ids E01… */ ]
}
```

| Field | Rule (enforced by `build_quiz.py`) |
|---|---|
| `slug` | the tutorial folder name, equal to the slug built |
| `tutorial_title` | exactly the front-matter `title` of `index.md` (`inspect_tutorial.py` → `title`) |
| `n_items` | from `inspect_tutorial.py`: multiple of 5 in [20, 30] |
| `minutes` | 1.5 × `n_items`, rounded up to a multiple of 5 |
| `pass_pct` | always `80` |

## Item

```json
{
  "id": "E07",
  "type": "single",
  "concept": "The permutation p-value (Section 8.3)",
  "stem": "Suppose a placebo test covers 25 states, and the treated state has the third-largest MSPE ratio. What is its permutation p-value?",
  "options": [
    {"text": "…", "correct": false, "feedback": "…"},
    {"text": "…", "correct": true,  "feedback": "Correct. …"}
  ],
  "explanation": "Section 8.3: the p-value is the rank divided by the number of states, 3/25 = 0.12. …"
}
```

| Field | Rule |
|---|---|
| `id` | `P01`…/`E01`…, sequential in display order, unique (`format_bank.py` renumbers) |
| `type` | `single` (3–5 options, exactly 1 correct; use 4), `multi` (≥3 options, ≥2 correct; use 4–5), `tf` (exactly `["True","False"]`, 1 correct) |
| `concept` | neutral topic + section / Key-result reference; shown to failing students |
| `stem` | question text; trusted inline HTML + KaTeX allowed |
| `options[].feedback` | non-empty for every option (exam wrong-option feedback must not leak the key) |
| `explanation` | "Key idea", shown only with the full key |

Stems must be unique across both sets (normalized). Items display in array order; options display in
array order (no shuffling), so the author controls key positions.

## Markup

- Inline HTML: `<b> <i> <sub> <sup> <br> <code>`. Literal `<` → `&lt;`.
- Math (KaTeX, rendered in the browser): inline `\( … \)`, display `\[ … \]`. The `$…$` math of
  the post must be rewritten. In JSON every backslash is doubled:
  `"stem": "The ATT is \\( \\frac{1}{T_1} \\sum_{t > T_0} (Y_{1t} - \\hat Y_{1t}) \\)."`
- `$` is reserved for currency (`$500`); the validator rejects `$` followed by anything but a digit.
  Write "dollars" when no number follows.
- Unicode is fine for light notation: ×, −, ≈, ÷, ∆, ⇒. Hats, bars and sums go in KaTeX.
- **Writing rules** (validator ERRORS): no em dash (—), no possessive (`California's`, `states'`), no
  contraction (`don't`, `it's`) in any visible text. Rephrase with "of": "the weights of the donors".

## House style for the JSON file

Compact layout (easy diffs and hand edits): one key per line for item fields, one option per line,
two-space indentation, UTF-8, `ensure_ascii=False`. After any programmatic edit (or after inserting or
moving items), normalize the file and renumber ids in display order with (from the site root):

```bash
.venv/bin/python -I .claude/skills/write-quiz/scripts/format_bank.py <slug>
```

## Engine facts the author can rely on

- Practice: answer → "Check" → verdict + every option marked with its feedback + Key idea.
- Exam: free navigation and flags; on submit, below 80% the review shows only the student's picks,
  feedback on their *wrong* picks, "At least one option that also applies was not selected" for
  incomplete multi answers, and the concept label. At 80%+ the full key unlocks and a certificate is
  printable. Retakes are unlimited (attempts counted per browser).
- Countdown = `meta.minutes` in both modes; warnings at 5:00 and 1:00; auto-submit at 0.
- The page uses the site palette, dark only like the site, with "Back to the tutorial" and "All
  tutorials" links, and a Google Translate globe (English, Spanish, Japanese; English is authoritative).
- The certificate and the report name the tutorial and the issuer "Carlos Mendez · carlos-mendez.org".
- The focus sounds player is part of every page: eight sounds (Glass bells by default), a pulse (Off by
  default) and a volume, generated in the browser, silent until the reader presses Play, and faded out
  when a quiz ends. It does not depend on the bank (see SKILL.md, Focus sounds player).
