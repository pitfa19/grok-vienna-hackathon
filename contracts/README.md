# Contracts (frozen: change only with an OK from two humans)

All lanes talk **only through files in `vault/brokerage/`**. No lane imports another lane's code
except `contracts/vault.py` (read/write helpers, owned by lane B). Every file is plain markdown or JSONL,
so the folder opens in Obsidian.

```
vault/brokerage/
  company/     overview.md, listings.xml (dated read-only copy), rules.md
  people/      director.md, ana.md, marko.md       (one human + one bot each)
  tasks/       <id>.md        assignments between people
  specs/       <id>.md        what the software company should build or fix
  tools/       <name>/        shipped tools: tool.py, eval.jsonl, README.md
  approvals/   <id>.md        "Needs you" items
  log/events.jsonl            every action by every agent, tool and human
```

## Event: one line in `log/events.jsonl`
```json
{"ts":"2026-12-18T16:05:12","actor":"bot:ana","human":"ana","type":"tool_call",
 "ref":"tasks/enq-042","text":"Searching listings under €250k in Split","data":{}}
```
`actor`: `human:<name>` · `bot:<name>` · `factory` · `tool:<name>` · `audit`.
`type`: `task_created | task_done | tool_call | tool_result | tool_exception | approval_requested |
approval_decided | spec_created | spec_updated | build_started | build_done | eval_passed | eval_failed |
tool_shipped | message`.
`text` is the one line people see (≤ 120 chars). Only `human:*` actors may write `approval_decided`.

## Spec: `specs/<id>.md`
```markdown
---
id: spec-listing-copy
status: proposed      # proposed | approved | building | eval_failed | shipped | rejected
source: audit         # audit | request
evidence: [log line refs or task ids]
tool: listing-copy
version: 1
approved_by: null     # set only by a human click
---
## Problem   ## What the tool does   ## Data it may use   ## Eval cases
```

## Approval: `approvals/<id>.md`
```markdown
---
id: appr-007
kind: spec | ship | send     # approve a spec, ship a tool, send something outside
ref: specs/spec-listing-copy
asked_by: audit
owner: director
status: pending              # pending | approved | rejected
decided_by: null
---
One plain sentence: what happens if you click Approve.
```

## Tool: `tools/<name>/`
`tool.py` exposes `run(input: dict) -> dict` and raises on bad input. `eval.jsonl` holds cases
`{"input": {...}, "expect": {...}}`. The runner (lane D) logs every call and every exception as events.
