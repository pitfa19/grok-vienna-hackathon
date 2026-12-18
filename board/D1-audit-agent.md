---
id: D1-audit-agent
lane: D
title: Audit agent: events.jsonl -> spec or spec delta
status: proposed
human: null
agent: none
branch: card/D1-audit-agent
paths: [loop/audit.py]
depends_on: [contracts, E1-seed-vault]
updated: 2026-12-18T15:50
---
Grok reads the log and finds broken processes (not people), writes specs with evidence.

## Done when
Running loop/audit.py on the seed log writes specs/spec-listing-copy.md + an approvals/ item; on a tool_exception it bumps version, adds an eval case and asks for approval.

## Requests

## Log
- 15:50 created (proposed)
