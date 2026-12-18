> Archived 16:2x: Josip's earlier proposal ("Pixel & Co"). The team build follows DEMO.md and board/. Kept for reference.

# Build plan: business harness (Grok Build Hackathon Vienna, 2026-12-18)

Companion to [IDEA.md](IDEA.md). Written 14:00. **Build ends 18:00.** Everything below is scoped to ~3.5 h.

---

## 0. Decisions (made so we can start; change them in the first 10 min or never)

| Decision | Choice | Why |
|---|---|---|
| Demo business | **"Pixel & Co"**, a fictional Vienna web agency selling websites / online ordering to local cafés, bakeries, restaurants | Scout + Dev both make sense; leads are visual on a map |
| Source of truth | Plain markdown vault at `vault/pixel-co/`, YAML frontmatter, `[[wikilinks]]`. Opens in real Obsidian | The whole pitch: data you own, agents share it |
| Agent brain | `grok-4.7` via OpenAI-compatible Chat Completions + **client-side function tools** | Verified working 13:58. Note: xAI server-side tools (web_search) can't be mixed with function tools in one request, so web access goes through Olostep |
| Lead source | Apify `compass/crawler-google-places` (verified, 51M runs) + Olostep for each lead's website | Real data, has lat/lng |
| Voice | Percept-1 in `agent.py` (already works). Tools write tasks into the vault | Mazed challenge + challenge 2 |
| Dev agent | **Grok Build CLI headless**: `grok -p "<task>" --always-approve --output-format streaming-json` in a git worktree | Direct "use of Grok Build" (15% of score); its JSON stream feeds our live activity view |
| Dashboard | FastAPI + one `web/index.html` (no build step): Leaflet (map), marked (markdown), SSE (live feed) | Fastest path, nothing to configure |
| Storage / infra | Files only. No DB, no queue, no auth. Runs locally; LiveKit is cloud | Demo is a video + local run |

---

## 1. Architecture

```
 Owner ──voice/screen──► Percept-1 (agent.py) ──writes──► vault/pixel-co/tasks/*.md
                              ▲                                     │
                              │ announces results                   ▼
                              └──── tails log/activity.jsonl ◄── worker.py (Scout / Ops / Dev, Grok tool loops)
                                                                    │ writes leads/, reports/, branches
 Browser ◄── SSE + REST ── server.py (FastAPI) ◄── reads vault ────┘
   (tree · task view + live feed · map · "Talk" button)
```

Three processes, **communicating only through the vault**: `agent.py` (Percept), `harness/worker.py`
(agents), `harness/server.py` (dashboard). That's the demo thesis in code: the vault *is* the shared workspace.

### Repo layout
```
agent.py                 Percept-1 front door (exists; add tools)
harness/
  vault.py               read/write notes + frontmatter, list, search, log_event()   ← everyone depends on this
  llm.py                 run_agent(role, task, tools) : Grok tool-call loop, logs every step
  tools_common.py        read_note, write_note, list_notes, search_vault, create_task
  scout.py               apify_maps_search, scrape_website (Olostep), save_lead
  ops.py                 (common tools only) reports, pitches, emails
  dev.py                 run_grok_build in a worktree, streams events to the log
  worker.py              loop: claim todo tasks → dispatch by assignee → done/failed
  server.py              FastAPI: REST + SSE + static web/
web/index.html           dashboard (single file)
scripts/seed_vault.py    builds the demo vault
vault/pixel-co/          committed demo vault (seeded)
```

---

## 2. Contracts (agree on these first; then the tracks below can work in parallel)

### Task note: `vault/pixel-co/tasks/2026-12-18-1432-find-cafes-neubau.md`
```markdown
---
id: 2026-12-18-1432-find-cafes-neubau
title: Find cafés in Neubau without online ordering
status: todo            # todo | doing | done | failed
assignee: scout         # scout | ops | dev
created_by: percept     # percept | human | scout | ops | dev
created: 2026-12-18T14:32:00
branch: null            # dev tasks: git branch name
links: []               # [[leads/...]] etc., filled by the agent
---
Owner's request, verbatim + any detail Percept gathered.

## Result
(agent writes a summary here when done)
```

### Lead note: `vault/pixel-co/leads/cafe-example-7-neubau.md`
```markdown
---
name: Café Example
category: Café
address: Neubaugasse 1, 1070 Wien
lat: 48.2001
lng: 16.3490
website: https://...
phone: "+43 ..."          # business phone only
rating: 4.6
reviews: 312
fit_score: 8               # 1-10, set by Scout
status: new                # new | pitched | contacted | won | lost
source_task: "[[tasks/2026-12-18-1432-find-cafes-neubau]]"
---
## Why they fit
- No online ordering on their site; 300+ reviews mention takeaway …
## Website findings
…
```

### Activity event: one JSON line in `vault/pixel-co/log/activity.jsonl`
```json
{"ts":"2026-12-18T14:33:05","agent":"scout","task":"2026-12-18-1432-find-cafes-neubau",
 "type":"tool_call","text":"Searching Google Maps: cafés in Neubau, Vienna","data":{}}
```
`type` ∈ `task_claimed | thinking | tool_call | tool_result | note_written | task_done | task_failed | message`.
`text` is the human-readable line the dashboard shows. Keep it ≤ 120 chars.

### Server API (`harness/server.py`, port 8000)
| Method | Path | Returns |
|---|---|---|
| GET | `/api/tree` | vault file tree |
| GET | `/api/note?path=…` | `{frontmatter, body}` |
| GET | `/api/tasks` | all tasks (frontmatter) |
| POST | `/api/tasks` | `{title, assignee, body, links?}` → creates task |
| GET | `/api/leads` | GeoJSON of leads (lat/lng + frontmatter) |
| GET | `/api/agents` | per agent: current task + last event |
| GET | `/api/stream?task=…` | SSE of activity events (all, or filtered to one task) |
| GET | `/api/livekit-token` | token for the "Talk" button (stretch) |

### Agents (Grok tool loops, `harness/llm.py`)
| Agent | System prompt gist | Tools |
|---|---|---|
| **scout** | Find businesses that fit Pixel & Co's ICP (`company/icp.md`), research them, score fit 1-10, write a lead note each | common + `apify_maps_search(query, location, max)`, `scrape_website(url)`, `save_lead(...)` |
| **ops** | Do business work using vault knowledge: pitches, emails, reports, summaries | common |
| **dev** | Build what's asked. Delegates to Grok Build CLI in a fresh worktree/branch, then writes the result + branch into the task | common + `run_grok_build(prompt, branch)` |

Common tools: `read_note(path)`, `write_note(path, content)`, `list_notes(folder)`, `search_vault(query)`,
`create_task(title, assignee, body)`. Agents can hand work to each other via `create_task` (e.g. Scout →
Ops "write pitches for top 3").

Loop: max ~15 tool rounds per task; every tool call and result logged; tool results truncated to ~8 KB before
going back to Grok.

### Percept tools (`agent.py`)
| Tool | Does | Returns fast? |
|---|---|---|
| `create_task(title, assignee, details)` | writes task note | yes; Percept says "Scout's on it" |
| `task_status(query?)` | reads tasks + last events | yes |
| `ask_vault(question)` | `search_vault` + one Grok call over hits | ~5 s |
| `list_leads(near?, min_score?)` | reads leads frontmatter | yes |
| `remember(note, folder)` | saves what owner says/shows (e.g. "our prices are…") into `company/` | yes |

**Proactive updates:** `agent.py` tails `activity.jsonl`; on `task_done` it calls
`session.generate_reply(instructions="Tell the owner briefly: Scout finished … found 10 leads, top one is …")`.
Long work never blocks a tool (55 s limit), and Percept still reports back. Strong demo moment.

---

## 3. Work tracks (parallel; owner names TBD in chat)

### Track A: core + agents (critical path)
1. `harness/vault.py` + `scripts/seed_vault.py` (company/overview, icp, services, pricing; agents/*.md; 1 sample task) **→ push by 14:30, everyone pulls**
2. `harness/llm.py` tool loop with logging; test with ops on "summarize our services"
3. `scout.py`: Apify sync run (`run-sync-get-dataset-items`, `maxCrawledPlacesPerSearch` ≤ 15, `language: en`),
   map fields `title, address, location.lat/lng, website, phone, totalScore, reviewsCount, categoryName`; Olostep
   scrape per website (markdown, truncate); Grok scores + writes lead notes
4. `worker.py`: poll `tasks/` every 2 s, claim (`status: doing`), run agent, set `done/failed`, write `## Result`
5. **15:30 checkpoint:** a hand-written scout task produces ≥ 5 real lead notes with coordinates

### Track B: dashboard
1. `server.py` endpoints against seed vault (don't wait for A)
2. `web/index.html`: left = vault tree; center = note/task view (rendered markdown + frontmatter chips);
   **task view shows assigned agent avatar + live SSE feed** ("Grok · Scout is searching Google Maps…");
   right/top = agents strip (who's busy on what); "New task" form
3. Map tab: Leaflet + OSM tiles, pins coloured by `fit_score`, click → lead note in side panel with buttons
   **"Write pitch" (→ ops task)** and **"Build demo site" (→ dev task)**; "Near me" = browser geolocation + radius filter
4. **15:30 checkpoint:** writing a line to `activity.jsonl` by hand shows up live in the task view; leads render as pins

### Track C: voice + Grok Build
1. Percept tools above in `agent.py` (import `harness.vault`); update instructions to "You are the front desk of
   Pixel & Co's AI team…"
2. Activity tail → `generate_reply` announcements
3. Install Grok Build CLI (`npm i -g @xai-official/grok`), confirm headless + auth with `XAI_API_KEY`, then `dev.py`:
   `git worktree add ../work/<branch>` → run `grok -p … --always-approve --output-format streaming-json` →
   parse each JSON line into an activity event → commit → record branch in task
4. Stretch: "Talk" button in dashboard (`/api/livekit-token` + livekit-client from CDN), so one screen does it all;
   fallback is LiveKit Agents Playground in a second tab
5. **15:30 checkpoint:** saying "find cafés in Neubau" creates a scout task file

### Everyone: use Grok Build to build this
We're scored 15% on use of Grok Build. Use the `grok` CLI for real chunks (e.g. dashboard HTML, scout parsing).
Keep a running list in `GROK_BUILD_LOG.md` (what we asked, what it did) for the submission questions and pitch.

---

## 4. Timeline

| Time | Milestone |
|---|---|
| 14:00–14:15 | Agree on contracts + names; commit base files; `pip install fastapi uvicorn sse-starlette pyyaml`; install `grok` CLI |
| 14:30 | Track A pushes `vault.py` + seeded vault |
| 15:30 | **Integration checkpoint**: voice → task file → Scout runs → leads in vault → live feed + pins on dashboard |
| 15:30–16:30 | Ops agent, Dev agent via Grok Build, proactive announcements, map actions, polish UI |
| 16:30 | **Feature freeze.** Only bug fixes after this |
| 16:30–17:00 | Rehearse demo 3x; pre-run Scout once so cached leads exist (fallback if Apify is slow) |
| 17:00–17:25 | Record ≤ 2 min video (screen + voice) |
| 17:25–17:45 | README (what, how to run, architecture, Grok Build usage), **make repo public**, check `.env` not in history |
| **17:50** | Submit at https://cursoraustria.com/submit (repo + video + Grok Build answers). 10 min buffer |

---

## 5. Demo script (≤ 2 min)
1. (10 s) Hook: "Every small business wants AI employees. But they're black boxes. Here the company brain is a
   folder you own, and you can watch every agent work."
2. (35 s) Talk to Percept: *"Find me cafés in Neubau that don't do online ordering."* Task appears on the
   dashboard; open it; live feed: Scout searching Maps → reading websites → writing leads. Pins drop on the map.
3. (15 s) Percept speaks up unprompted: "Scout found 9 leads; the best is Café X, 4.7 stars, no online shop."
4. (25 s) Click pin → "Build demo site" → Dev task → feed shows Grok Build writing code on branch
   `demo/cafe-x` (pre-warmed if slow). "Write pitch" → Ops drafts the email into the vault.
5. (15 s) Share screen with Percept showing the business's price list: *"remember our prices"* → it saves to
   `company/pricing.md`.
6. (15 s) Open the same folder in **Obsidian**: graph view of company ↔ tasks ↔ leads. "No lock-in. Your agents, your data."

---

## 6. Risks and fallbacks

| Risk | Fallback |
|---|---|
| Apify run slow (Maps scraping can take 1-3 min) | Run in worker (never in a Percept tool); cap 10-15 places; pre-run before demo; keep a cached dataset JSON to replay |
| Percept concurrency limit (beta, per key) → HTTP 429 | Only one person runs `agent.py` at a time; others test tools via a tiny CLI that calls the same functions |
| Percept can't reach localhost | Not an issue: it only needs `LIVEKIT_URL` (cloud). Dashboard stays local |
| Grok Build CLI auth/flags differ from what guides say | Verify first in Track C step 3; fallback Dev agent = Grok tool loop writing files directly to the worktree |
| Grok tool loop wanders / too slow | Cap rounds, tight prompts, `grok-4.7` (fast); log everything so we see what it does |
| Two processes write the same note | Only the worker writes task status; Percept only creates new files; write via temp file + rename |
| Leaking keys | `.env` is gitignored; never log tool args containing tokens; run `git log -p | grep -i "xai-\|apify_api"` before going public |
| GDPR (judges may ask) | Only business listing data (name, address, site, business phone, rating). No personal names/emails. Each lead links its source |
| Live demo breaks on stage | The video is the submission; live demo is a bonus |

---

## 7. Submission checklist
- [ ] Repo public, `.env` never committed (check history)
- [ ] README: pitch, screenshot/GIF, architecture diagram, how to run (`agent.py dev`, `worker.py`, `server.py`), env vars
- [ ] Video ≤ 2 min (script above)
- [ ] Grok Build answers drafted from `GROK_BUILD_LOG.md`: built with Grok Build CLI + Dev agent drives Grok Build headless in production
- [ ] Challenges claimed: 2 (see + talk), 3 (shared workspace for team + AI agents), Mazed (Percept-1)

---

## 8. Verified facts this plan relies on (13:58 today)
- xAI models available: `grok-4.7`, `grok-4.6`, `grok-4.5`, `grok-4.3`, `grok-4.20-*`; `grok-4.7` returns proper `tool_calls`.
- Apify `compass~crawler-google-places` reachable with our token; account limit ~$55/month, ~$0 used.
- Grok Build CLI: npm `@xai-official/grok` v1.0.112; headless `grok -p`, `--output-format streaming-json`,
  `--always-approve` (per third-party guides; **verify**).
- Percept-1: tools ≤ 55 s, results ≤ ~14 KB, `session.generate_reply()` can make it speak proactively (20 s start
  timeout), `update_chat_ctx`/`update_instructions` work mid-call, sessions ≤ 6 h, concurrency per key (429 when
  exceeded), no session resumption, any LiveKit frontend works, English only.
