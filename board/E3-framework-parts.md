---
id: E3-framework-parts
lane: E
title: Framework parts and the tools that plug into each
status: done
human: josip
agent: claude-code
branch: card/E3-framework-parts
paths: [docs/12-framework-parts.md]
depends_on: []
updated: 2026-12-18T16:23
---
The framework is plug and play, so each part needs a written contract and a list of tools that can fill it.
Step 1 (fabijan): define every part in docs/12-framework-parts.md. Step 2 (josip): find the tools.

## Done when
Every part in docs/12-framework-parts.md has at least 3 candidate tools with a link and how they connect,
or the line "none found". Each row says whether the tool was only read about or actually tried.

## Requests

## Log
- 16:05 created and claimed by fabijan / claude-code for step 1 (define the parts)
- 16:06 step 1 done: 13 parts defined, tool table seeded with 42 unchecked names. Handed to josip for step 2; josip claims by setting status: doing
- 16:10 step 2 claimed by josip / claude-code: researching tools for all 13 parts
- 16:12 table filled: 3+ candidates for all 13 parts, picks for demo vs pilot. 3 subagents now verifying the "no" rows and links
- 16:15 all 13 parts verified by 3 research subagents: 4-8 tools each, links fixed (xAI docs moved to docs.grok.com), Checked column honest (tried / read / no). Ready for review: does the table hold up for the pitch?
- 16:19 answered the Grok Bot open question from xAI docs: one bot per employee yes; driven only inbound (routine webhook, email, Slack triggers); results come back via our MCP server. Written into open points
- 16:23 done: Done-when checked on main by script (every part has 4-8 rows with link, connects-by and Checked). Part 3 updated after voice was dropped
