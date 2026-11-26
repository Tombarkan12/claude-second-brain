---
name: process-raw
description: Process the second-brain inbox. Use when the owner says "process raw", "process the inbox", or asks to file new Raw items. Finds every Raw/ file not yet in LOG.md, routes it with the INDEX.md rules, writes or updates Wiki notes, self-checks them, and appends a "## Run" block (processed, Needs review, Skipped work content, Issues) to LOG.md.
---

# process-raw

Turn unprocessed files in `Raw/` into linked Wiki notes, then log and report the run.

The global rules in `CLAUDE.md` are binding throughout: Raw is immutable, no work content, no sensitive numbers, the wikilink rules, and ask-before. `INDEX.md` holds the routing and file rules. Where this skill and `CLAUDE.md` disagree about processing, this skill wins. Where they disagree about anything else, `CLAUDE.md` wins.

## Unattended runs

If no user is present (a scheduled task, CI, an automated eval), **never ask questions or wait for answers.** Anything that needs a decision goes under **Needs review** in the run block, and that Raw file stays unlogged so the next run picks it up again. Examples: an ambiguous route, a new folder, a change to `INDEX.md` or `CLAUDE.md`. Everything else in this procedure runs as normal.

In an interactive run, ask-before items (new folders, deletions, renames, INDEX/CLAUDE rule changes) can be asked in the session. If the owner doesn't answer in the session, they go under Needs review.

---

## Step 1 — Load context
1. Read `INDEX.md`, then `AboutMe.md`. AboutMe is how you recognise people, places, providers and projects.
2. Note today's date (`YYYY-MM-DD`). It is the run date and the date for any entry whose source has no date.

## Step 2 — Find unprocessed files
1. List every file in `Raw/`.
2. Read `LOG.md`. A file is **processed** only if its filename appears on a line directly under a `## Run …` heading, in the form `- YYYY-MM-DD | <filename> → …`. Filenames that appear only under `### Needs review`, `### Skipped (work content)` or `### Issues` are **not** processed.
3. Unprocessed = Raw files − processed files. If none are unprocessed, skip to Step 6 and write a run block that says so.
4. **Pair originals with their companions:** a non-Markdown file (PDF, image, scan) and an `.md` file with the same base name are one item. Process them together and log both. An original with no companion is still an item of its own.

## Step 3 — Triage and route each item
Read the item in full, including any original it is paired with. Then apply these checks in order. The first one that matches decides.

1. **Work content** (anything belonging to the owner's employer: roadmaps, customers, colleagues, internal email) → do not process and do not quote it anywhere. List it under `### Skipped (work content)` with one line saying why. Leave it unlogged.
2. **`Status: proposed`** (a requested change to `INDEX.md` or `CLAUDE.md`) → do not apply it. List it under `### Needs review`. Leave it unlogged.
3. **INDEX routing rules, in order** (INDEX §2). The first rule that matches wins:
   1. The owner said where (`Suggested place:` or an explicit instruction in the text) → put it there, unless that folder doesn't exist (then go to rule 4).
   2. Exactly one folder clearly fits → place it there.
   3. Two or more folders could fit, or none does → **Needs review**, with the 2–3 likeliest paths.
   4. A new folder seems needed → **Needs review** (or ask, if interactive), proposing a name and parent folder. Never create a folder without the owner's OK.
   5. A matching existing subfolder → use the subfolder, not its parent.
   6. One item can feed several notes (topic note + hub notes). Plan every note it touches.

   Check INDEX §2 "Scenarios" for worked examples before deciding a case is ambiguous.

Anything sent to Needs review or Skipped is **not** written to `Wiki/`.

## Step 4 — Write the Wiki notes
For each routed item, create or update every note it touches.

**Find before you create.** Check the INDEX §6 registry and search `Wiki/` for an existing note on the topic or entity. Adding to an existing note beats creating a new one.

**New note:**
- Name: `<topic>.md` in kebab-case with no date. It must be unique across the vault; if it would clash, make it more specific. Email notes use the same name as the Raw email.
- Header, exactly:
  ```
  # <Title>
  Folder: <full path, e.g. Wiki/Home>
  Updated: YYYY-MM-DD
  Summary: <one line — what this note is for>

  ---
  ```

**Entries (new or existing note):**
- Put new entries at the top of the body under `### YYYY-MM-DD`, using the date from the source. If the source has none, use the run date and add `(date not in source)`.
- Facts only, as stated in the source. Mark anything uncertain with `(unconfirmed)`. Never guess.
- When you edit an existing note, set `Updated:` to the run date.

**Sensitive data:** never write ID or passport numbers, full card numbers, bank account numbers or passwords into any `.md` file. The last 4 digits of a card are fine (`card ending 1111`). The original stays in Raw.

**Links** (CLAUDE.md wikilink rules):
- Link people, projects, places, providers and recurring payments on their first mention in each note, using `[[note-name]]` or `[[note-name|text]]`.
- Non-`.md` files keep their extension: `[[receipt.pdf]]`.
- Only link to notes that exist or that you create in this run.

**Hub notes:** if an entity now appears in 2+ notes and has no hub, create one in the folder that fits it. The hub summarizes the entity and links every note about it. When a note about an entity is added, add a link to it in the entity's existing hub. Every person and project hub must be linked from `AboutMe.md`.

**Email notes:** use the standard header plus the INDEX §4 sections (Summary, Action items / amounts / dates, Attachments, Full text). Link every attachment under `## Attachments`. **No links inside `## Full text`.** Also update the affected topic and hub notes.

**Sources:** every note ends with `## Sources`, listing each Raw file its facts came from: `- [[2026-10-02-boiler-service]] — service visit, $180`. Originals (PDF, images) get linked here too; never copy them into `Wiki/`.

**INDEX.md:** add each new note to §6 under its folder, as `` - `name.md` — one-line description ``. Add subfolders to §1 only once the owner has approved them.

## Step 5 — Self-check
Run these checks on **every note created or edited in this run**, plus `AboutMe.md` and `INDEX.md` if you touched them. Fix whatever you can. Anything you can't fix goes under `### Issues` in the run block.

- [ ] **Header:** title, `Folder:` matches the note's real location, `Updated:` is the run date if edited, `Summary:` is present, `---` follows.
- [ ] **Name:** kebab-case, and no other file in the vault has the same base name.
- [ ] **Entries:** newest first, each under `### YYYY-MM-DD`, with no facts that aren't in the source.
- [ ] **Links resolve:** every `[[target]]` (minus any `|text`) matches an existing `Wiki/` note, a root note, or a `Raw/` file, including the extension for non-`.md` files.
- [ ] **No links** inside `## Full text` of email notes.
- [ ] **Sources:** the note ends with `## Sources` and lists every Raw file from this run that fed it (both halves of an original+companion pair).
- [ ] **Hubs:** each entity that now spans 2+ notes has a hub, the hub links the new note, and AboutMe links every person and project hub.
- [ ] **Privacy:** no ID or passport numbers, full card numbers, account numbers or passwords. Scan for long digit runs (8 or more digits, with or without spaces or dashes) and check each one.
- [ ] **No work content** in any note.
- [ ] **Raw untouched:** the `Raw/` file list is the same as in Step 2 and no Raw file was edited. If the vault is a git repo, `git status --porcelain -- Raw/` must be empty.
- [ ] **INDEX §6** lists every new note.

## Step 6 — Log and report
Append **one** block to the end of `LOG.md`. Never edit earlier run blocks.

```
## Run YYYY-MM-DD
- YYYY-MM-DD | <raw filename> → [[note-a]], [[note-b]] | created / edited

### Needs review
- <raw filename> — <why> — options: <path A> / <path B>

### Skipped (work content)
- <raw filename> — <one line why>

### Issues
- <note or raw filename> — <what the self-check found that could not be fixed>
```

- One processed line per Raw file; an original and its companion get a line each. The date on each line is the run date. Use `created`, `edited`, or `created / edited` for the notes the file touched.
- Only processed files go directly under `## Run`, because those lines are what mark a file as processed.
- Write `- none` under any heading that has nothing.

Then show the owner the same report in the session, with a one-line summary on top: N processed, N needs review, N skipped, N issues. For each processed file, say where it went (folder and note).
