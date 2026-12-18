---
id: E1-seed-vault
lane: E
title: Seed vault/brokerage with synthetic data
status: done
human: lovro
agent: claude-code
branch: card/E1-seed-vault
paths: [vault/]
depends_on: [contracts]
updated: 2026-12-18T16:24
---
Synthetic brokerage from Fabijan's pilot case. No real names or data.

## Done when
`vault/brokerage/` has company/, people/ (director, ana, marko), 8 synthetic listings incl. one with no price, 1 enquiry, and ~10 events showing listing copy rewritten by hand 3x.

## Requests

## Log
- 15:50 created (proposed)
- 16:12 claimed by lovro / claude-code
- 16:24 done (b483a00): vault/brokerage/ seeded. Planted: 4 hand rewrites of listing copy + 1 ad hoc bot run (audit trigger), L-107 has no price (tool_exception trigger), traps L-103 over cap / L-104 sold / L-105 unknown / L-106 wrong city, private note in company/private-notes.md. People match voice/agent.py TEAM (ana, marko, ivana). See vault/brokerage/README.md.
