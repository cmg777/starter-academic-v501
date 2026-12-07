"""Shared paths and tutorial metadata for the write-quiz scripts (carlos-mendez.org tutorials).

  tutorial    content/tutorials/<slug>/index.md                     (read-only, except links by link_quiz.py)
  bank        .claude/skills/write-quiz/banks/<slug>.json           (source, not published)
  fact-check  .claude/skills/write-quiz/checks/<slug>_factcheck.py  (source, not published)
  log         .claude/skills/write-quiz/logs/<slug>_YYYYMMDD.md     (source, not published)
  page        content/tutorials/<slug>/quiz/index.html              (published; generated, never hand-edited)

Run every script from the site root with `.venv/bin/python -I`.
"""
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
ROOT = SKILL_DIR.parents[2]  # write-quiz -> skills -> .claude -> site root
TUTORIALS = ROOT / "content" / "tutorials"

BANK_DIR = SKILL_DIR / "banks"
CHECK_DIR = SKILL_DIR / "checks"
LOG_DIR = SKILL_DIR / "logs"
TEMPLATE = SKILL_DIR / "assets" / "_template.html"
SITE_URL = "https://carlos-mendez.org/"
ISSUER = "Carlos Mendez · carlos-mendez.org"


def die(msg: str, code: int = 2):
    sys.stderr.write(f"ERROR: {msg}\n")
    sys.exit(code)


def check_slug(slug: str) -> str:
    slug = slug.strip().strip("/")
    if slug.startswith("content/tutorials/"):
        slug = slug.removeprefix("content/tutorials/")
    if not re.fullmatch(r"[A-Za-z0-9_\-]+", slug) or not (TUTORIALS / slug / "index.md").is_file():
        die(f"no tutorial content/tutorials/{slug}/index.md")
    return slug


def parse_selection(args) -> list[str]:
    """['python_sc101'] or ['a,b'] -> slugs."""
    out = []
    for a in args:
        out += [check_slug(s) for s in a.split(",") if s.strip()]
    return list(dict.fromkeys(out))


def tutorial_dir(slug):
    return TUTORIALS / slug


def source_path(slug):
    return TUTORIALS / slug / "index.md"


def front_matter(slug) -> str:
    text = source_path(slug).read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return m.group(1) if m else ""


def tutorial_title(slug) -> str:
    m = re.search(r'^title:\s*(.+)$', front_matter(slug), re.M)
    if not m:
        die(f"{slug}: no title in front matter")
    t = m.group(1).strip()
    if len(t) >= 2 and t[0] == t[-1] and t[0] in "\"'":
        t = t[1:-1]
    return t


def bank_path(slug):
    return BANK_DIR / f"{slug}.json"


def check_path(slug):
    return CHECK_DIR / f"{slug}_factcheck.py"


def page_path(slug):
    return TUTORIALS / slug / "quiz" / "index.html"


def page_url(slug):
    return f"{SITE_URL}tutorials/{slug}/quiz/"


def tutorial_url(slug):
    return f"{SITE_URL}tutorials/{slug}/"


if __name__ == "__main__":
    s = check_slug(sys.argv[1] if len(sys.argv) > 1 else "python_sc101")
    print(s, tutorial_title(s), page_path(s), page_url(s))
