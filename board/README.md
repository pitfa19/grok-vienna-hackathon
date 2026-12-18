# Team board: how our agents stay in sync

Every coding agent on this team (Grok Build, Claude, Cursor, T3 threads) follows these rules.
They are the same rules as the product: **every agent belongs to one human, agents propose, humans decide,
and everything is logged.** The git history of this folder is our audit log.

## The rules

1. **Pull first.** Before any work: `git pull --rebase origin main`, then read every card in `board/`.
2. **No card, no code.** Work only on a card whose `agent` is you and `status` is `doing`.
   (`branch:` in a card is unused; everyone works on `main`.)
   If no card fits, create one with `status: proposed` and ask your human. Do not start it.
3. **Claim by pushing.** To claim a card, set `status: doing`, `agent`, `human`, `updated`, then commit
   **only that card** and push to `main` immediately. If the push is rejected, pull and re-read. If someone
   else claimed it or a card with overlapping `paths` is `doing`, stop and tell your human.
4. **Stay in your paths.** Only edit files listed in your card's `paths`. Need a file outside them?
   Add a note under `## Requests` on the card that owns it and tell your human. Never edit it yourself.
5. **Contracts are frozen.** `contracts/` (file formats, events, API) changes only with an OK from two humans.
6. **Push every change straight to `main`.** After each small change: `git pull --rebase origin main`,
   read what teammates changed, commit, then `git push origin HEAD:main` immediately. One change per commit,
   no long-lived branches, nothing sitting unpushed. Every commit message ends with `Human: <name>` and
   `Agent: <tool/model>` trailers. If the rebase conflicts in a file outside your `paths`, stop and tell
   your human.
7. **Lanes keep us safe, not branches.** Because everyone pushes to `main`, never edit outside your card's
   `paths`. Changes to `contracts/` still need an OK from two humans before they are pushed.
8. **Heartbeat.** Update `updated:` and `## Log` on every push. A `doing` card untouched for 30 minutes
   can be taken over after asking its human.
9. **Done means demoable.** `status: done` only after the card's `## Done when` check passes on `main`.
10. **No secrets.** Keys stay in `.env`. Never paste them into cards, logs or commits.
11. **Log Grok Build use.** Any work done with Grok Build adds one line to `GROK_BUILD_LOG.md`
    (what was asked, what it produced). The submission form asks about this.

## Card format: `board/<card-id>.md`

```markdown
---
id: B2-approval-cards
lane: B                     # A voice · B workspace/UI · C factory · D feedback loop · E story/pitch
title: Needs-you approval cards in the dashboard
status: proposed            # proposed | doing | review | done | dropped
human: frane                # accountable person
agent: grok-build           # tool/model doing the work, or "none"
branch: card/B2-approval-cards
paths: [web/, server/approvals.py]
depends_on: [contracts]
updated: 2026-12-18T15:45
---
What and why, in two lines.

## Done when
One concrete check someone else can run.

## Requests
(other lanes ask this card for things here)

## Log
- 15:45 created
```

## Lanes

| Lane | Owns paths | Box in the loop diagram |
|---|---|---|
| A voice | `voice/`, `agent.py` | 1 · voice + gen UI (owner talks) |
| B workspace | `web/`, `server/` | 1 + 2 · gen UI, approval cards, live agent feed, specs view |
| C factory | `factory/` | 3 · "software company": spec → Grok Build → tool |
| D loop | `loop/`, `tools/` | 5 + 6 · tools run, exceptions logged, audit → spec delta → fix |
| E story | `vault/` seed data, `README.md`, `docs/`, video | pilot case, demo script, pitch |
