# Second Brain — INDEX

> **Claude: read this file first, every time, then `AboutMe.md`.** INDEX is the map and the rulebook (binding). AboutMe is context about the owner's people and projects — use it for routing; INDEX wins on conflict. Operating instructions are in `CLAUDE.md`.

### How it works: Raw → Wiki
- **`Raw/`** is the single inbox. Everything new lands here — typed notes, emails, receipts, scans — from any device. **Nothing in Raw is ever edited, renamed, moved or deleted.**
- **`Wiki/`** is the organized, linked knowledge. Only Claude writes here, by processing Raw.
- **`LOG.md`** lists every Raw file that has been processed. A Raw file not in LOG.md is unprocessed.

### Root files
| File | Purpose |
|---|---|
| `INDEX.md` | This file: folders, routing and file rules |
| `AboutMe.md` | Who the owner is: family, home, projects. Root hub of the wiki |
| `CLAUDE.md` | Operating instructions for Claude Code |
| `LOG.md` | Processing log: which Raw file went into which Wiki notes, plus run reports |

---

## 1. Folders

### Top-level
| Folder | What goes here |
|---|---|
| `Raw/` | **Every new item.** Immutable. Originals (PDF, images, scans) stay here permanently |
| `Wiki/` | Organized notes, written by Claude only |

### Wiki folders
| Folder | What goes here |
|---|---|
| `Wiki/Home/` | The house and household: maintenance, appliances, contractors, the car, shopping, recipes, home how-tos |
| `Wiki/Family/` | People and family life: partner, kids, appointments, school, gifts, important dates |
| `Wiki/Payments/` | Bills, subscriptions, recurring payments, insurance, warranties, receipts, due dates |
| `Wiki/Projects/` | Personal projects with a goal and an end: side builds, learning, trips, renovations |
| `Wiki/Docs/` | Personal documents: passport, licences, certificates, official paperwork |

### Known subfolders
_(none yet)_ — Claude keeps this table complete once subfolders are approved.

**Out of scope:** work content of any kind (the owner's employer, its customers, colleagues, roadmaps, internal email). Never stored here. If it lands in Raw, Claude skips it and flags it.

---

## 2. Where things go — routing rules

Apply in this order. **The first rule that matches wins.**

1. **The user said where → do exactly that.** Their instruction beats every rule below. Only exceptions: work content (refuse), or the folder doesn't exist (rule 4).
2. **Exactly one folder clearly fits → put it there.** Don't ask. Report it in one line: what, how, where. Use `AboutMe.md` to recognise people, places and projects.
3. **Two or more folders could fit, or none does → Needs review.** Leave the Raw file unprocessed (not in LOG.md), list it under "Needs review", and offer the 2–3 likeliest paths.
4. **A new folder seems needed → ask first.** Propose a name and a parent folder, and wait for an OK. Never create a new top-level folder without explicit OK.
5. **The item belongs to an existing subfolder → use the subfolder,** not its parent.
6. **One Raw item can feed several notes** (e.g. a receipt → a payment note + a person's hub note). Update all of them.

### Scenarios (worked examples)
| The owner sends | Claude does |
|---|---|
| "Boiler serviced today, $180" | Clear fit → entry in `Wiki/Home/boiler-home.md`. |
| A receipt PDF for home hardware | PDF stays in Raw. Clear fit → note in `Wiki/Payments/`, PDF linked under `## Sources`. |
| An email from the home insurer about renewal | Email note in `Wiki/Payments/`, attachments stay in Raw and are linked. |
| "Treehouse idea for the kids — put this in Projects" | User said where → `Wiki/Projects/`, even though Family could fit. |
| A receipt for a stroller | Ambiguous (Payments for the receipt, Family for kid gear) → Needs review. |
| "Start tracking a kitchen renovation, make it its own folder" | New folder → asks: "Create `Wiki/Projects/Kitchen Renovation/`?" |
| Passport renewal confirmation | Clear fit → `Wiki/Docs/`. No passport number in any `.md` file. |
| A forwarded email from the owner's employer | Work content → skipped and flagged. |

---

## 3. File rules (non-negotiable)

1. **Notes are plain Markdown** (`.md`).
2. **Names**, all `kebab-case`:
   - **Raw notes:** `YYYY-MM-DD-<topic>.md` (e.g. `2026-10-02-boiler-service.md`). Files dropped in without a date keep their name.
   - **Raw emails:** `email-YYYY-MM-DD-<sender>-<topic>.md`
   - **Raw files** (PDF, image, scan): keep the original name; if unclear, `YYYY-MM-DD-<topic>.<ext>`. A companion note describing it shares the base name.
   - **Wiki topic notes:** `<topic>.md`, no date (e.g. `boiler-home.md`, `car-subaru.md`)
   - **Wiki email notes:** same name as the Raw email
   - Every Wiki note name is **unique across the vault.** If a name would clash, make it more specific.
3. **One topic per note.** Prefer adding to an existing note over making a new one.
4. **Every Wiki note starts with this header:**

   ```
   # <Title>
   Folder: <full path, e.g. Wiki/Home>
   Updated: YYYY-MM-DD
   Summary: <one line — what this note is for>

   ---
   ```

   …and **ends with a Sources section:**

   ```
   ## Sources
   - [[2026-10-02-boiler-service]] — service visit, $180
   ```

5. **Newest entries at the top** of a note's body, each under `### YYYY-MM-DD`. If the source has no date, use the date it was processed and mark it `(date not in source)`.
6. **Facts only**, as stated in the source. No guessing. Mark anything unconfirmed with `(unconfirmed)`.
7. **Links:** `[[note-name]]` wikilinks (filename without `.md`; include the extension for other files: `[[receipt.pdf]]`). Full rules in `CLAUDE.md`.
8. **Sensitive numbers:** original documents may stay in Raw as files. **Never** copy ID/passport numbers, full card numbers, bank account numbers or passwords into any `.md` file. Last 4 digits of a card are fine.

---

## 4. Attachments and emails

### Attachments (PDF, PNG, JPG, …)
- The **original stays in `Raw/`**, as-is. It is never copied or moved into `Wiki/`.
- Wiki notes **link to it** under `## Sources`: `- [[<filename.ext>]] — <what it is>`
- A file with no companion note still gets a Wiki note (what it is, date, key facts) so search can find it.

### Emails
Save each email to `Raw/` as `email-YYYY-MM-DD-<sender>-<topic>.md` in this format. Attachments go to `Raw/` as separate files.

```
# <Subject>
Captured: YYYY-MM-DD
Source: <how it was captured>

---
From: <name> <email>
To: <names>
Date: YYYY-MM-DD
Subject: <subject>

## Summary
<3–5 lines>

## Action items / amounts / dates
- …

## Attachments
- <filename> — <what it is>

## Full text
<complete email body, quoted replies trimmed>
```

On processing, Claude creates the Wiki email note (standard header + the same sections), links entities, links attachments, links the Raw email under `## Sources`, and updates affected topic and hub notes. No links inside `## Full text`.

---

## 5. Capturing from other devices
Any device that can drop a file into `Raw/` can feed the brain (a synced folder, a phone app, a mail rule). Captured notes use this header:

```
# <Title>
Captured: YYYY-MM-DD
Source: <device / app>
Suggested place: <Wiki folder or note — optional>

---
<the content, as given>
```

Requests to change `INDEX.md` or `CLAUDE.md` are captured with `Status: proposed` and are only applied after the owner approves.

---

## 6. Wiki note registry
Claude keeps this list current. Files that are not notes (PDF, images) are not listed.

### Home
- `boiler-home.md` — gas boiler: service history, pressure, next service
- `car-subaru.md` — hub: 2019 Subaru Outback, maintenance and insurance
- `pancakes.md` — Sam's pancake recipe

### Family
- `sam-rivera.md` — hub: Sam (partner)
- `mia-rivera.md` — hub: Mia (daughter)
- `noah-rivera.md` — hub: Noah (son)
- `mia-dentist.md` — Mia's dental care, Dr. Patel
- `mia-birthday.md` — Mia's birthday plans and gift ideas
- `noah-pumpkin-farm-trip.md` — Noah's class trip checklist

### Payments
- `greenfield-mutual.md` — hub: home and car insurer
- `car-insurance-subaru.md` — car insurance terms and payments
- `email-2026-11-03-greenfield-insurance-home-renewal.md` — home insurance renewal email
- `internet-brightline-fiber.md` — home internet bill and promo end date
- `hardware-store-maple-hollow.md` — Maple Hollow Hardware receipts

### Projects
- `plotwise.md` — hub: Plotwise garden-planner app
- `treehouse.md` — treehouse with the kids, spring 2027

### Docs
- `passport.md` — passport renewal status and fees
