#!/usr/bin/env python3
"""Privacy check: scan every file that would be committed for private data.

Checks
  1. Terms from privacy_denylist.txt (gitignored, case-insensitive, one per line, # comments).
  2. Real-looking email addresses. Reserved example domains (example.com/.org/.net and
     their subdomains) are allowed.

Files scanned: git-tracked files plus untracked files that are not gitignored
(i.e. everything `git add -A` would stage). Binary files are skipped.
LICENSE is exempt from the denylist check (it carries the author's name) but is
still checked for email addresses.

Exit codes: 0 = clean, 1 = hits found, 2 = setup error (no denylist, git failed).
Matched denylist terms are never printed — only their line number in the denylist.

Usage: python scripts/privacy_check.py [--denylist PATH]
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DENYLIST = ROOT / "privacy_denylist.txt"
DENYLIST_EXEMPT = {"LICENSE"}
ALLOWED_EMAIL_DOMAINS = ("example.com", "example.org", "example.net")

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@((?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,})")


def load_denylist(path: Path) -> list[tuple[int, str]]:
    terms = []
    for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        term = raw.strip()
        if term and not term.startswith("#"):
            terms.append((n, term.casefold()))
    return terms


def candidate_files() -> list[str]:
    out = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT, capture_output=True, check=True,
    ).stdout
    return sorted({p for p in out.decode("utf-8").split("\0") if p})


def read_text(path: Path) -> str | None:
    data = path.read_bytes()
    if b"\0" in data[:8192]:
        return None  # binary
    return data.decode("utf-8", errors="replace")


def email_allowed(domain: str) -> bool:
    d = domain.lower()
    return any(d == a or d.endswith("." + a) for a in ALLOWED_EMAIL_DOMAINS)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--denylist", type=Path, default=DEFAULT_DENYLIST)
    args = ap.parse_args()

    if not args.denylist.is_file():
        print(f"ERROR: denylist not found: {args.denylist}\n"
              f"Copy privacy_denylist.example.txt to privacy_denylist.txt and add your terms.",
              file=sys.stderr)
        return 2
    terms = load_denylist(args.denylist)

    try:
        files = candidate_files()
    except (OSError, subprocess.CalledProcessError) as e:
        print(f"ERROR: could not list git files: {e}", file=sys.stderr)
        return 2

    hits = 0
    for rel in files:
        path = ROOT / rel
        if not path.is_file():
            continue  # deleted in working tree
        text = read_text(path)
        if text is None:
            continue
        check_terms = rel not in DENYLIST_EXEMPT
        for lineno, line in enumerate(text.splitlines(), 1):
            if check_terms:
                folded = line.casefold()
                for n, term in terms:
                    if term in folded:
                        print(f"{rel}:{lineno}: denylist term #{n}")
                        hits += 1
            for m in EMAIL_RE.finditer(line):
                if not email_allowed(m.group(1)):
                    print(f"{rel}:{lineno}: email address ({m.group(0)})")
                    hits += 1

    if hits:
        print(f"\nFAIL: {hits} hit(s) in {len(files)} files scanned.")
        return 1
    print(f"OK: {len(files)} files scanned, no hits ({len(terms)} denylist terms).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
