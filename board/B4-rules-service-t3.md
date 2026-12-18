---
id: B4-rules-service-t3
lane: B
title: Rules service + workspace page on a T3 Code agent backend (app/)
status: doing
human: fabijan
agent: claude-code (claude-fable-5-2)
branch: card/B4-rules-service-t3
paths: [app/, seed/, .gitignore]
depends_on: []
updated: 2026-12-18T16:50
---
One person, one bot, running end to end: the director's message becomes a task for Ana, her bot drafts a reply,
asks Marko's bot one question, Ana approves, the director is told. Then audit -> spec -> build -> ship.
Each bot is a T3 Code thread, so the engine is a setting (Grok Build by default, Claude, Codex, Gemini, Pi).

Built on the mini before this session saw the board, so it overlaps B1, B2 and C1 and uses other formats:
the second brain is a Google Drive folder copied into each bot's folder (`seed/` is the offline copy),
specs are GitHub issues with label `spec`, and the session log is `data/sessions/<person>.jsonl`.
It does not read or write `vault/brokerage/` yet.

Entry point for voice (lane A): `POST /api/chat` with `{"user": "director", "text": "..."}`.

## Done when
`uv run --with fastapi --with uvicorn app/server.py`, then in the page as Ivan: "Give the Novak enquiry to Ana."
A task appears for Ana with a draft in review, Marko cannot approve it, Ana can, and Ivan's bot reports it.

## Requests

## Log
- 16:17 first full run passed on the Grok CLI backend (assign, match, ask Marko twice, draft in review)
- 16:25 approval rules, second enquiry and audit -> issues #3 and #4 passed
- 16:38 card created and claimed, code pushed to main. T3 backend is in the code, not yet rerun
- 16:50 Fabijan's decision: he is the only one coding, the others do the demo. Coding cards of other lanes and the implementation spec (it described T3 as a hidden backend, not what he wanted) are removed
