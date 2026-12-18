---
id: B1-vault-lib-server
lane: B
title: contracts/vault.py + FastAPI server (REST + SSE on events.jsonl)
status: proposed
human: null
agent: none
branch: card/B1-vault-lib-server
paths: [contracts/vault.py, server/]
depends_on: [contracts]
updated: 2026-12-18T15:50
---
Shared read/write helpers every lane imports, plus the API the dashboard uses.

## Done when
Appending a line to events.jsonl by hand shows up within 2 s on /api/stream; POST /api/approvals/<id> sets decided_by from the human, never from an agent.

## Requests

## Log
- 15:50 created (proposed)
