#!/usr/bin/env python3
"""link_quiz.py: link a tutorial quiz from the tutorial (write-quiz).

usage: .venv/bin/python -I .claude/skills/write-quiz/scripts/link_quiz.py <slug[,slug]> [--check] [--remove]

For each tutorial whose page content/tutorials/<slug>/quiz/index.html exists:
  1. the "Quiz" button in the front-matter `links:` of index.md, placed after "Web app" (else after the
     last Slides or app button, else at the end of the list);
  2. a "Quiz" bullet in the bundle README.md, under "## Companions" (created if missing);
  3. a check (not an edit) that the post body links to quiz/index.html: the call-to-action paragraph is
     written by hand, at the end of the summary section, in the tutorial writing style.
Edits are textual and idempotent. --remove takes the button and the README line out. --check reports
what would change (exit 1 if anything would change or the call-to-action is missing).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import quizcommon as Q  # noqa: E402

BUTTON = ('- icon: clipboard-check\n  icon_pack: fas\n  name: "Quiz"\n  url: quiz/index.html\n')
README_LINE = "- **Quiz** (`quiz/index.html`): Practice and Exam self-assessment, built by the `write-quiz` skill from `.claude/skills/write-quiz/banks/{slug}.json`."
CTA_RE = re.compile(r"\]\(quiz/index\.html\)|href=\"quiz/index\.html\"")


def split_links(fm: str):
    """(before, links_block, after) of the front matter's top-level `links:` list."""
    m = re.search(r"^links:\n((?:- .*\n(?:  .*\n)*)+)", fm, re.M)
    if not m:
        return None
    return fm[:m.start(1)], m.group(1), fm[m.end(1):]


def entries(block: str) -> list[str]:
    return re.findall(r"- .*\n(?:  .*\n)*", block)


def set_button(text: str, keep: bool) -> str:
    m = re.match(r"(---\n)(.*?\n)(---\n)", text, re.S)
    if not m:
        Q.die("index.md has no YAML front matter")
    fm = m.group(2)
    parts = split_links(fm)
    if parts is None:
        if not keep:
            return text
        fm = fm + "links:\n" + BUTTON
    else:
        before, block, after = parts
        es = [e for e in entries(block) if not re.search(r'url:\s*"?quiz/index\.html"?', e)]
        if keep:
            names = [re.search(r'name:\s*"?([^"\n]*)"?', e).group(1) if re.search(r"name:", e) else "" for e in es]
            idx = next((i for i, n in enumerate(names) if n.lower() == "web app"), None)
            if idx is None:
                idx = max((i for i, n in enumerate(names) if re.search(r"slides|app", n, re.I)), default=len(es) - 1)
            es.insert(idx + 1, BUTTON)
        fm = before + "".join(es) + after
    return m.group(1) + fm + m.group(3) + text[m.end():]


def set_readme(text: str, slug: str, keep: bool) -> str:
    line = README_LINE.format(slug=slug)
    lines = [l for l in text.splitlines() if not l.startswith("- **Quiz** (`quiz/index.html`)")]
    text = "\n".join(lines) + "\n"
    if not keep:
        return re.sub(r"\n## Companions\n\n(?=## |\Z)", "\n", text)
    if "\n## Companions\n" in text:
        return re.sub(r"(\n## Companions\n\n(?:- .*\n)*)", lambda mm: mm.group(1) + line + "\n", text, count=1)
    # insert before "## Generated figures" when present, else append
    block = f"## Companions\n\n{line}\n\n"
    if "\n## Generated figures" in text:
        return text.replace("\n## Generated figures", "\n" + block + "## Generated figures", 1)
    return text.rstrip("\n") + "\n\n" + block.rstrip("\n") + "\n"


def main() -> int:
    args = sys.argv[1:]
    check, remove = "--check" in args, "--remove" in args
    sel = [a for a in args if not a.startswith("--")]
    if not sel:
        sys.stderr.write(__doc__.split("\n")[2] + "\n")
        return 2
    changed, problems = [], []
    for slug in Q.parse_selection(sel):
        keep = Q.page_path(slug).exists() and not remove
        if not keep and not remove:
            print(f"{slug}: no quiz/index.html yet (any stale link is removed)")
        src = Q.source_path(slug)
        old = src.read_text(encoding="utf-8")
        new = set_button(old, keep)
        if new != old:
            changed.append(f"{slug} index.md Quiz button")
            if not check:
                src.write_text(new, encoding="utf-8")
        readme = Q.tutorial_dir(slug) / "README.md"
        if readme.exists():
            old_r = readme.read_text(encoding="utf-8")
            new_r = set_readme(old_r, slug, keep)
            if new_r != old_r:
                changed.append(f"{slug} README.md Quiz line")
                if not check:
                    readme.write_text(new_r, encoding="utf-8")
        body = new.split("\n---\n", 1)[-1]
        if keep and not CTA_RE.search(body):
            problems.append(f"{slug}: the post body has no call-to-action linking quiz/index.html (write it by hand)")
    for x in changed:
        print(("would change: " if check else "changed: ") + x)
    for p in problems:
        print("MISSING: " + p)
    if not changed and not problems:
        print("up to date")
    return 1 if (check and changed) or problems else 0


if __name__ == "__main__":
    sys.exit(main())
