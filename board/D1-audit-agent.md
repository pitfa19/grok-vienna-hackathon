---
id: D1-audit-agent
lane: D
title: Audit agent: events.jsonl -> spec or spec delta
status: review
human: frane
agent: grok-build (grok-4.7)
branch: card/D1-audit-agent
paths: [loop/audit.py, GROK_BUILD_LOG.md]
depends_on: [contracts, E1-seed-vault]
updated: 2026-12-18T16:23
---
Grok reads the log and finds broken processes (not people), writes specs with evidence.

## Done when
Running loop/audit.py on the seed log writes specs/spec-listing-copy.md + an approvals/ item; on a tool_exception it bumps version, adds an eval case and asks for approval.

## Requests

## Log
- 15:50 created (proposed)
- 16:18 claimed by frane; built by Grok Build (grok-4.7) delegated from T3
- 16:23 review: loop/audit.py on main (9a73ace). Seed log writes spec-listing-copy plus a pending approval; a tool_exception on a shipped spec bumps the version and asks again.
