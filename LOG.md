# LOG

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

## Run 2026-11-25
- 2026-11-25 | 2026-10-02-boiler-service.md → [[boiler-home]] | created
- 2026-11-25 | 2026-10-14-car-oil-change.md → [[car-subaru]] | created
- 2026-11-25 | 2026-10-20-mia-dentist.md → [[mia-dentist]], [[mia-rivera]] | created
- 2026-11-25 | 2026-11-01-internet-bill.md → [[internet-brightline-fiber]] | created
- 2026-11-25 | 2026-11-05-plotwise-ideas.md → [[plotwise]] | created
- 2026-11-25 | 2026-11-07-hardware-store-receipt.md → [[hardware-store-maple-hollow]] | created
- 2026-11-25 | 2026-11-07-hardware-store-receipt.pdf → [[hardware-store-maple-hollow]] | created
- 2026-11-25 | 2026-11-08-passport-renewal.md → [[passport]] | created
- 2026-11-25 | 2026-11-10-car-insurance-receipt.md → [[car-insurance-subaru]], [[greenfield-mutual]], [[car-subaru]] | created / edited
- 2026-11-25 | 2026-11-12-treehouse-idea.md → [[treehouse]], [[mia-rivera]], [[noah-rivera]] | created
- 2026-11-25 | 2026-11-21-mia-birthday-ideas.md → [[mia-birthday]], [[mia-rivera]] | created / edited
- 2026-11-25 | email-2026-11-03-greenfield-insurance-home-renewal.md → [[email-2026-11-03-greenfield-insurance-home-renewal]], [[greenfield-mutual]] | created
- 2026-11-25 | noah-school-trip.md → [[noah-pumpkin-farm-trip]], [[noah-rivera]], [[sam-rivera]] | created
- 2026-11-25 | pancake-recipe.md → [[pancakes]], [[sam-rivera]] | created

### Needs review
- 2026-11-14-stroller-receipt.md — a purchase receipt for kid gear, so two folders fit (INDEX lists this exact case as ambiguous) — options: Wiki/Payments/stroller.md (linked from [[noah-rivera]]) / Wiki/Family/stroller.md
- 2026-11-18-kitchen-renovation.md — asks for a new folder — options: create Wiki/Projects/Kitchen Renovation/ (needs the owner's OK) / single note Wiki/Projects/kitchen-renovation.md
- 2026-11-16-laptop-purchase.md — a purchase with a warranty, bought mostly for Plotwise, so two folders fit — options: Wiki/Payments/laptop-techdepot.md (linked from [[plotwise]]) / Wiki/Projects/ (entry in [[plotwise]])
- note-from-sam.md — a mixed to-do list (house errand on Tuesday, pay Sam's mom $40 for kids' shoes, dishwasher tabs); "the thing for the house" is unclear — options: Wiki/Family/sam-rivera.md (to-dos) / split: Wiki/Home/shopping-list.md + Wiki/Family/sam-rivera.md / leave as a reminder only

### Skipped (work content)
- email-2026-11-19-northwind-q4-roadmap.md — internal Q4 roadmap email from the owner's employer (Northwind Freight); out of scope
