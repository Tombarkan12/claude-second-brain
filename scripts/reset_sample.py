#!/usr/bin/env python3
"""Reset the committed sample output so you can run "process raw" yourself.

What it does
  1. Deletes every .md note under Wiki/ (other files, such as .gitkeep, are kept).
  2. Resets LOG.md to its empty template.

It never touches Raw/. Afterwards, `git diff` shows what changed; `git checkout -- .`
restores the committed sample.

Usage: python scripts/reset_sample.py
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "Wiki"
LOG = ROOT / "LOG.md"

LOG_TEMPLATE = """# LOG

Processing log, maintained by Claude. A Raw file listed under a `## Run` heading is **processed**; anything in `Raw/` not listed is unprocessed.

Each run appends a block in this shape (see `CLAUDE.md` → LOG.md format):

```
## Run YYYY-MM-DD
- YYYY-MM-DD | <raw filename> → [[note-a]], [[note-b]] | created / edited

### Needs review
- <raw filename> — <why> — options: <path A> / <path B>

### Skipped (work content)
- <raw filename> — <one line why>
```

---

_(no runs yet)_
"""


def main() -> int:
    if not WIKI.is_dir():
        print(f"Wiki/ not found at {WIKI}; nothing to do.")
        return 1

    notes = sorted(p for p in WIKI.rglob("*.md") if p.is_file())
    for note in notes:
        note.unlink()
        print(f"removed  {note.relative_to(ROOT).as_posix()}")
    print(f"{len(notes)} note(s) removed from Wiki/.")

    LOG.write_text(LOG_TEMPLATE, encoding="utf-8", newline="\n")
    print("reset    LOG.md (empty template)")
    print("Raw/ untouched.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
