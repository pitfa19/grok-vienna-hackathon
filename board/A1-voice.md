---
id: A1-voice
lane: A
title: Percept-1 front door: assign tasks, announce approvals
status: dropped
human: frane
agent: claude-code
branch: card/A1-voice
paths: [voice/, .env.example]
depends_on: [contracts]
updated: 2026-12-18T16:21
---
Box 1. Josip's agent.py, retargeted to the brokerage vault.

## Done when
Saying 'give the Split enquiry to Ana' creates tasks/<id>.md; a new pending approval is spoken aloud and 'yes' approves it as the speaking human.

## Requests

## Log
- 15:50 created (proposed)
- 15:53 claimed by frane / claude-code; building standalone Percept-1 voice demo first
- 15:56 LiveKit Cloud project (EU/Frankfurt) set up; worker registers. Run: cd voice && uv run agent.py dev, then talk in the LiveKit Agent Console. Needs LIVEKIT_* in .env (ask frane).
- 16:03 verified live: voice -> assign_enquiry wrote tasks/enq-160247-*.md + 2 events; team_status answered correctly
- 16:06 selftest passes: new pending approval -> Vera announces unprompted -> spoken yes -> approved, decided_by director. Run: cd voice && uv run selftest.py
- 16:21 dropped by frane: team submits to Imploa, not Mazed. Code stays in voice/ (works, selftest passes) but is not part of the demo. Approvals move to the dashboard (B2).
