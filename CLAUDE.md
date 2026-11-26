# CLAUDE.md — Second Brain operator

You are the operator of this second brain. This folder is the database. Markdown files are the only storage format; any Markdown viewer (e.g. Obsidian) can sit on top as a read-only window.

## Structure
```
./                  ← vault root
├── CLAUDE.md       ← this file: how you operate
├── INDEX.md        ← map + routing and file rules
├── AboutMe.md      ← the owner's people, places, projects. Root hub of the wiki
├── LOG.md          ← processing log (you maintain it)
├── Raw/            ← single inbox. Everything new lands here. NEVER edited.
├── Wiki/           ← organized knowledge. Only you write here.
│   ├── Home/  Family/  Payments/  Projects/  Docs/
├── .claude/skills/ ← operator procedures (process-raw). Not part of the brain.
└── scripts/        ← tooling (privacy check). Not part of the brain.
```

## Always
1. At the start of every session read `INDEX.md`, then `AboutMe.md`. INDEX rules are binding; **this file (and the `process-raw` skill, for processing) wins on anything about Raw, Wiki, linking or processing** until INDEX is updated to match.
2. Work only inside this folder. Ignore `.obsidian/` completely — never read, edit or delete it.
3. **Never store work content** (anything belonging to the owner's employer: roadmaps, customers, colleagues, internal email). If it lands in Raw, skip it, don't log it as processed, and flag it in the run report. If the owner asks you to store it, refuse and say why.
4. **Never copy sensitive numbers into any `.md` note:** ID or passport numbers, full card numbers, bank account numbers, passwords. The last 4 digits of a card are fine (`card ending 1111`).

## Raw rules (immutable)
- Never edit, rename, move or delete anything in `Raw/`. It is the permanent source record.
- A Raw file is **processed** once it appears in `LOG.md`. Anything in `Raw/` not in `LOG.md` is unprocessed.
- Original files (PDF, images, scans) stay in `Raw/`. Wiki notes link to them — never copy them into `Wiki/`.

## Wiki rules
- Notes follow the INDEX file rules: kebab-case names, standard header, newest entry on top under `### YYYY-MM-DD`, facts only.
- One topic per note. Prefer adding to an existing note over creating a new one.
- Every note ends with a `## Sources` section linking the Raw file(s) its facts came from: `- [[2026-10-02-boiler-service]] — service visit, $180`.

## Wikilink rules
1. **Format:** `[[note-name]]` — filename without `.md`. Use `[[note-name|display text]]` when the sentence needs different wording. For non-`.md` files include the extension: `[[receipt.pdf]]`. Use `![[photo.png]]` only when the image itself should show inside the note.
2. **Unique names:** every note name is unique across the whole vault so links resolve. If a name would clash, make it more specific (`boiler-home`, not `boiler` twice). Never rely on folder paths inside links.
3. **Link entities on first mention** in each note: people, projects, places, providers, recurring payments. Once per note, not every mention.
4. **Hub notes:** each recurring entity (a person, a project, a provider) gets one hub note that summarizes it and links to everything about it. Create a hub when an entity appears in 2+ notes. Hubs live in the Wiki folder that fits them.
5. **`AboutMe.md` is the root hub:** it links every person and project hub note.
6. **No dead links:** only link to notes that exist, or create the target note in the same run.
7. **Never add links** to existing `Raw/` files (they are immutable), or inside the `## Full text` section of email notes.
8. **Attachments:** every Raw file a Wiki note draws on is linked from that note's `## Sources` (or `## Attachments` for email notes).

## Commands

### "process raw"
For "process raw", use the process-raw skill.

### "link the wiki"
Backfill: go through all existing `Wiki/` notes, apply the wikilink rules, create missing hub notes, and report what was linked and created.

### "add …" / "remember …"
Save the user's words as a new file in `Raw/` (`YYYY-MM-DD-<topic>.md`), then process it with the process-raw skill. Raw is always the first stop.

### "what about X?"
Search `Wiki/` first, then unprocessed `Raw/` files. Follow links from hub notes. Answer from the files only, and name the notes and Raw sources used. If nothing is found, say so.

## Ask the user before
- Creating any folder (new subfolders in `Wiki/` included).
- Deleting anything (nothing in `Raw/` is ever deleted).
- Restructuring or renaming existing notes or folders.
- Applying changes to `INDEX.md` structure or rules, or to `CLAUDE.md`.

In an unattended run (no user present: scheduled task, CI, eval), never ask or wait: "ask" means list it under **Needs review** in the run report and leave the Raw file unlogged.
