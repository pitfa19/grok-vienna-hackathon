---
id: B3-t3-shell
lane: B
title: T3 Code as the app base (backend kept, coding UI swapped for brokerage gen UI)
status: dropped
human: josip
agent: claude-code
branch: null
paths: [board/B3-t3-shell.md, "~/Projects/t3-brokerage (separate checkout, not in this repo)"]
depends_on: [contracts, E1-seed-vault]
updated: 2026-12-18T16:41
---
Josip's decision: use T3 Code (MIT, github.com/pingdotgg/t3code) as the app base for its backend (agent sessions,
threads, live event stream, approvals) and add our gen UI on top: people/tasks instead of coding threads,
"Needs you" approval cards, specs, tools, reading vault/brokerage/. T3 branding must be removed (TRADEMARK.md).
Kept outside this repo (2 GB monorepo); it will get its own public fork, linked from the README.
Timebox: if it does not run unchanged by 16:50, fall back to B1/B2 (plain dashboard).

## Done when
The forked app starts locally, shows vault/brokerage/ tasks and pending approvals, and Approve writes
approval_decided as human:<name>.

## Requests
- B1/B2: hold off or coordinate with josip; this card may replace the plain dashboard.

## Log
- 16:34 created and claimed by josip / claude-code; shallow clone + Node 26 / pnpm 12 install running
- 16:39 T3 Code runs locally from the fork (Node 26, pnpm 12, vp). Added /api/brokerage/state + /api/brokerage/action (auth required, decisions recorded as the clicking human) and a /brokerage gen-UI page (Needs you, tasks, live feed, specs, tools). Overlaps B4 (fabijan, 16:35): proposing B3 = reshaped T3 front end, B4 = rules service
- 16:41 dropped by josip: no T3 remap. Local fork left untouched in ~/Projects/t3-brokerage, nothing pushed from it
