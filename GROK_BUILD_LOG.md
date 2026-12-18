# Grok Build log

Short record of work done with Grok Build. The submission form asks how the project was built.

- 2026-12-18 16:23 CET — Grok Build (grok-4.7), for frane. Asked to build the D1 audit agent: read `vault/brokerage/log/events.jsonl`, ask Grok for the most important repeated process (not a judgement of a person), and write one proposed spec plus a pending director approval. Produced `loop/audit.py`. A live run against `grok-4.7` proposed `listing-copy` (six hand rewrites) and the script also bumps a shipped spec when the log contains a `tool_exception`. Commit `9a73ace6a73d406c1769f8de01a01bddb55c2a12`.
- 2026-12-18 16:10 to 16:25 CET — Grok Build CLI headless (grok-4.7), for fabijan. The first prototype in `app/server.py` ran every bot (director, Ana, Marko) as its own Grok Build session with a terminal: Ana's bot wrote its own listing matcher, asked Marko's bot two questions and produced a draft. A fourth Grok Build session ran the session audit and filed two specs as GitHub issues (#3, #4). A Grok Build run to build spec #3 was started and then stopped when the plan changed, so no tool came out of it.
