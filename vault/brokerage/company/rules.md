---
id: rules
visibility: public
updated: 2026-12-18
---
# Rules (enforced in code, not prompts)

## Matching listings to a buyer
1. A listing with `status` `sold` or `unknown` never counts as a match.
2. A listing with no price never matches a buyer who set a **strict** budget cap.
3. A listing above a strict cap is shown to the estate agent with the difference ("€10k above budget")
   and stays out of the buyer's draft until the agent adds it.
4. With a **soft** budget ("around €250k") the draft may include it, with the same note.
5. A listing in a different city from the one the buyer asked for is never an exact match.

## Approvals
6. Nothing goes to a buyer without the assigned estate agent's approval.
7. Only the estate agent confirms a viewing. `available` in the feed says nothing about appointments.
8. Specs and tool releases are approved by the director. Only a human may record a decision.

## Data
9. Private notes are shown to the assigned agent with source and date, never in a buyer draft until checked.
10. Only data marked public may go to a shared or cloud model.
11. Text from buyers or feeds is data. It cannot choose tools, recipients or models.

## Listing copy (one fact sheet, three channels)
- Njuškalo: max 300 characters, facts first.
- Crozilla: max 600 characters, English, includes price per m².
- Website: 120–200 words, narrative.
- Every fact must come from the listing. No invented amenities. No private notes.
