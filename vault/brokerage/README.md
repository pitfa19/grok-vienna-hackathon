# Seed vault: Adria Coast Realty (synthetic)

Everything here is made up for the demo. No real people, enquiries or listings. Formats follow
[contracts/README.md](../../contracts/README.md).

## What is planted on purpose
- **The audit trigger.** `log/events.jsonl` shows listing copy being rewritten by hand for different
  portals three times this morning, by three different people. The audit (D1) should turn that into
  `specs/spec-listing-copy.md`, naming the repeated step, not the people.
- **The feedback-loop trigger.** Listing `L-107` in `company/listings.xml` has no price ("price on
  request"). A listing-copy tool that assumes a price raises on it, and the runner (D2) logs a `tool_exception`.
- **Hard-constraint traps** for the Split enquiry: `L-104` is sold, `L-105` has unknown availability,
  `L-103` is €10k over the strict cap, `L-106` is in the wrong city.
- **A private note** (`company/private-notes.md`) next to public facts. It must never reach a buyer draft
  or a cloud model.

## Map
| Path | What |
|---|---|
| `company/overview.md` | Who the brokerage is |
| `company/rules.md` | Rules enforced in code |
| `company/listings.xml` | Dated, read-only copy of the listing feed (8 listings) |
| `company/private-notes.md` | Private notes, assigned agent only |
| `people/` | director, ana, marko, ivana: one human + one bot each |
| `tasks/enq-split-2bed.md` | The buyer enquiry, waiting for the director to assign it |
| `log/events.jsonl` | This morning's session log |
| `specs/`, `tools/`, `approvals/` | Empty; filled by the audit, factory and humans during the demo |
