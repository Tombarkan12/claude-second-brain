# claude-second-brain

A personal knowledge base where **Claude Code is the operator**. You drop anything into an inbox folder; Claude files it into a linked Markdown wiki, logs what it did, and tells you what it couldn't decide.

This repo is a reusable **template** with a fictional persona and synthetic sample data. It contains no real personal data.

## The model: Raw → Wiki

```
  you, any device                Claude Code                     you
 ─────────────────          ──────────────────────          ─────────────
  notes, emails,     ──▶     Raw/   (immutable inbox)
  receipts, scans              │
                               │  "process raw"
                               ▼   routing rules (INDEX.md)
                             Wiki/  (organized, linked notes)
                               │
                               ▼
                             LOG.md  ── run report ──▶   review "Needs review"
```

- **`Raw/`** — the single inbox. Never edited, moved or deleted: it is the permanent source record. Originals (PDFs, images) stay here.
- **`Wiki/`** — organized notes (`Home`, `Family`, `Payments`, `Projects`, `Docs`). Every note has a standard header, `[[wikilinks]]`, and a `## Sources` section pointing back to Raw.
- **`LOG.md`** — which Raw file went where. Each run ends with a report, including **Needs review** for anything ambiguous.

Routing, in order: **you said where → do it · one clear fit → place it · ambiguous → Needs review · new folder → ask first.** Work content is refused; full card and ID numbers never enter a note.

## Layout

| Path | What |
|---|---|
| `CLAUDE.md` | Operating instructions for Claude Code |
| `INDEX.md` | Folder map, routing rules, file rules |
| `AboutMe.md` | The (fictional) owner — used for routing. Root hub |
| `LOG.md` | Processing log and run reports |
| `Raw/` | 18 synthetic sample items covering every routing rule |
| `Wiki/` | Sample output of the first run, committed so you can browse it |
| `scripts/privacy_check.py` | Pre-commit privacy scan |
| `scripts/reset_sample.py` | Clears the sample output so you can run it yourself |

## What the sample shows

The committed `Wiki/` and `LOG.md` are the result of one `process raw` run over the 18 sample items:

- **14 items filed** into linked Wiki notes, each with `## Sources` back to Raw.
- **4 under Needs review** — ambiguous routes and a new-folder request, left unprocessed for you to decide.
- **1 work email refused** — skipped and flagged, never stored.
- **Card number masked** — only the last 4 digits reach a note.

Read the run report at the end of [`LOG.md`](LOG.md).

## Quickstart

1. Clone this repo and `cd` into it.
2. Run `python scripts/reset_sample.py` to clear the sample output (Raw/ is untouched).
3. Run `claude` (Claude Code) in the folder.
4. Say **`process raw`**.
5. Compare your `LOG.md` with the committed sample: `git diff`.

Optional: open the folder as an Obsidian vault to browse the wiki and its links.

## Privacy check

Before committing, scan every file that would be committed for private terms and real-looking email addresses:

```
cp privacy_denylist.example.txt privacy_denylist.txt   # then add your own names, places, etc.
python scripts/privacy_check.py
```

- `privacy_denylist.txt` is gitignored. One term per line, case-insensitive, `#` for comments.
- Email addresses are flagged unless they use `example.com`, `example.org` or `example.net`.
- Exit code `0` = clean, `1` = hits found, `2` = denylist missing or git unavailable.
- Matched denylist terms are never printed, only their line number in the denylist.
- `LICENSE` is exempt from the denylist check (it carries the author's name); it is still checked for emails.

## License

MIT — see `LICENSE`.
