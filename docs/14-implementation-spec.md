# 14 Implementation spec (hackathon instance)

Written 18 Dec 2026, 16:35 Vienna. Build ends 18:00. This replaces the stack in the 16:10 plan: the agent backend is now T3 Code, and the app is a reshaped copy of T3 Code.

## Problem

A director and staff who never open a terminal need to hand work to each other through their own bots, approve what the bots prepare, and get new tools built by an outside software company. The first build ran each bot as a Grok Build CLI session behind our own web page. That ties the framework to one agent and to our own thin UI.

## Solution

Take the T3 Code source (`pingdotgg/t3code`, MIT) and reshape it for people who are not developers.

- **T3 is the agent backend.** One T3 thread per person. The engine behind a thread is a setting, so any agent plugs in: Grok Build (`cursor` / `grok-4.7`, the hackathon default), Claude, Codex, Gemini, or Pi for local and self-hosted models.
- **T3 runs on the client's own network.** Environments link over Tailscale, so the bots and the company data can stay on a machine the client owns.
- **Voice first.** Mazed Percept-1 is the main way in. The director assigns by voice, and staff talk to their own bot. Owner: Frane.
- **Generated UI.** T3 already renders pages a bot generates inline in the thread. We keep that and add side panels with generated UI: the to-do list, the draft with approve and reject, and the spec canvas.
- **No manual or coding parts.** Terminal, diffs, git, worktrees, model pickers and developer settings are removed or hidden from the non tech roles.

## What stays from the first build

| Part | Choice |
|---|---|
| Second brain | Google Drive folder `grok-vienna-demo`, copied with `rclone` into each bot's folder: `shared/` plus that person's own folder |
| Company rules service | `app/server.py`: tasks, ownership, who may approve, who may open the canvas |
| Bot to bot | `app/hq`: `assign`, `ask`, `draft`. A colleague's bot gets one question and nothing else |
| Matching | The bot starts with only a terminal and writes its own script, until a shipped tool exists in `tools/` |
| Audit | One agent run over the logged sessions, writes specs, filed as GitHub issues with label `spec` |
| Canvas | GitHub Issues, visible to the director and the software company only |
| Tool build | An agent builds the spec in a git worktree and opens a PR. Accepting it puts the tool in every bot's `tools/` |

## Roles

- Ivan, director: assigns, sees the canvas, runs the audit.
- Ana and Marko, estate agents: own bot, own to-do list, approve their own drafts. No canvas.
- anpit, software company: canvas only, builds and ships tools.

## Boundaries

- Synthetic data only. No real client data, no real buyer names.
- Nothing is sent to a buyer. Approval is always a human click or a spoken yes that the app records.
- No real login. The demo uses a role switcher.
- Bots are separated by folder and by the rules service, not by a sandbox. We do not claim hard isolation.
- A thread started through T3 on Fabijan's mini runs with his engine setup. For the demo that is fine. For a client, T3 runs under the client's own account.

## Implementation decisions

1. A bot turn is one call: first `t3 thread start --provider <p> --model <m> --wait --json <person folder> -`, then `t3 thread send --wait --json <thread> -`. The company rules go in the first message of the thread.
2. Each person's folder is a T3 project (`t3 project add <folder>`), so the thread's working directory is that person's slice of the second brain.
3. The engine per person is configuration, default `cursor` / `grok-4.7`.
4. `hq` reads its token from a file in the bot's folder, because T3 threads do not take per-thread environment variables.
5. The reshaped T3 app talks to the rules service for tasks, drafts and the canvas, and to T3 itself for the conversation.
6. The voice agent posts what the person said to the same entry point as typed text: `POST /api/chat` with `{"user": "<person>", "text": "..."}`.

## Verified so far

- Grok CLI backend, on the mini at 16:17: director message, assignment, Ana's bot writes a matcher, asks Marko's bot twice, draft in review. Sold, no price and wrong city listings were excluded. Marko's confidential price did not leak.
- T3 as backend, on the mini at 16:30: `t3 thread start` with `cursor` / `grok-4.7` in Marko's folder ran a shell command and answered in 28 s. `t3 thread send` on the same thread answered in 19 s. Rules given in the first message held.
- `t3 thread show --json` returns messages but not tool calls, so the audit log needs another source for the commands a bot ran.

## Not verified

- Building and running the T3 Code source, and how long reshaping its UI takes.
- Audit to issue, build to PR, ship to `tools/`.
- Percept-1 wired to the app.
- The submission rules.

## Order of work

1. Switch the existing rules service to the T3 backend behind one function, so a working demo exists on T3 within minutes.
2. Get the T3 Code source building, in a place Frane can clone, and tell him where voice plugs in.
3. Strip the developer parts and add the side panels.
4. Audit, build, ship.

If step 2 or 3 is not running by 17:00, the demo is the existing web page on the T3 backend, and the reshaped T3 app is shown as the direction.
