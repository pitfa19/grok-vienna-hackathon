> Archived 16:2x: Josip's earlier proposal ("Pixel & Co"). The team build follows DEMO.md and board/. Kept for reference.

# Idea: a business harness (working name TBD)

> Proposal for discussion. Comment on the PR / ping in chat if it clashes with your idea.

## One-liner
**Your company's brain is a folder you own.** Every business gets an Obsidian-compatible vault (company data,
tasks, leads, agents). A team of Grok agents reads and writes that vault and does the company's work: sales
prospecting, ops, even code. A web dashboard mirrors the vault; open any task or branch and you see which Grok
is on it and what it's doing *right now*. You can just talk to it (Percept-1 voice + screen vision).

## Why (what we found)
- "AI employees for small business" is crowded (Sintra, Marblism, Vendasta, Gusto Cofounder, Every). They are
  mostly black boxes: you can't see what the AI knows or is doing.
- "Vault as agent memory" is proven for individuals (Obsidian Mind, ObsidianOS, Obsidian's agent connectors),
  but a shared, company-level version is the gap people keep pointing at.
- **Our differentiators:** open data (plain markdown you own, opens in real Obsidian), transparency (live agent
  activity per task), and a voice front door (Percept-1).

## Architecture
```
vault/<business>/
  company/   overview.md, customers.md, products.md ...   (indexed company data)
  tasks/     <date>-<slug>.md   (frontmatter: status, assignee agent, branch)
  leads/     <company>.md       (contact, address, lat/lng, fit score, why)
  agents/    scout.md, dev.md, ops.md   (role, current task)
  log/       activity.jsonl     (every agent action -> streamed to dashboard)
```

| Piece | What it does | Tech |
|---|---|---|
| **Percept (front door)** | Owner talks / shares screen; it creates and updates tasks and notes, routes work to agents | `agent.py`, Percept-1 + LiveKit, `@function_tool`s that write the vault |
| **Scout agent** | Finds potential clients, researches them, scores fit | Grok + Apify (Google Maps actor) + Olostep (scrape their sites) |
| **Ops agent** | Reports, emails, analysis, pitch briefs from company notes | Grok |
| **Dev agent** | Builds what the company needs: works on a git branch, opens a PR | Grok + git/GitHub |
| **Dashboard** | Note tree, task view with live agent feed (SSE from `activity.jsonl`), **map of leads** | FastAPI + single HTML page + Leaflet |

Plain files + a file watcher. No database.

## The map ("business trip" mode)
Like restaurants on Google Maps, but pins are potential clients the Scout already researched and scored. Open
the map in a new city and see who's worth visiting; tap a pin for a pitch brief; ask Percept "anything worth
visiting within 1 km?". Existing field-sales tools (Badger Maps, SPOTIO, Salesforce Maps) mostly map your
*existing* CRM accounts and plan routes; ours discovers *new* prospects with AI. In this design the map is
just a view of the Scout's `leads/` notes.

## Demo flow (≤ 2 min)
1. Owner to Percept: "Find me 10 shops in Vienna without online ordering." A Scout task appears; click it and
   watch it work live; lead notes appear; pins drop on the map.
2. Tap a pin: "Write a pitch for them" (Ops), "Build them a demo order page" (Dev, on a branch).
3. Open the same folder in real Obsidian: everything is there and linked.

## Hackathon fit
Challenge 2 (see + talk), Challenge 3 (shared workspace for a team and its AI agents), Mazed (Percept-1).
Heavy agent capability (30% of score) and a visual demo.

## Build order (each step demoable on its own)
1. Vault layout, task format, activity log, generic Grok worker loop with tools
2. Scout agent (highest demo value)
3. Dashboard: note tree, task view + live feed, map
4. Percept tools to create tasks by voice
5. Dev agent (riskiest, last)

## Open questions
- Demo business + who it sells to (e.g. a Vienna web agency hunting local shops without websites)?
- Name?
- GDPR: scrape business listings only (name, address, website), no personal data.
