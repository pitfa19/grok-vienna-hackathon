# Hackathon context for coding agents

> Read this before doing any work in this repo. This is a **one-day hackathon build**:
> optimize for a working, demoable agent by the deadline. Avoid over-engineering.

## Event: Grok Build Hackathon Vienna

| | |
|---|---|
| Date | **Friday, 18 Dec 2026** (Vienna time, CET / GMT+1) |
| Venue | WU Wien Library & Learning Center, Welthandelsplatz 1, 1020 Wien |
| Organizer | SpaceXSI for Vienna, Austria (hosts: Muhlis Olcay, Abdul Basit Banbhan, Daria Rybakova) |
| Registration | https://luma.com/spacexai-vienna |
| Size | ~200–300 builders. Solo or teams of up to 4 |
| Motto | "No pitch decks. No slideware. Just agents that work." |

### Schedule (CET)
- **10:00** Doors open and team formation
- **12:00** Build starts. Teams lock at this point.
- **18:00** Build ends. **Submissions close. This is the hard deadline.**
- 18:00–19:30 Judging and food
- 19:30–20:30 Winners announced and demos
- 20:30–21:00 Networking

That leaves **6 hours of build time**. Aim for a working demo by about 17:00 and use the last hour to polish and prepare the demo.

## Prize tracks (≈ €4,000 cash + €500 credits)
1. **1st place overall (SpaceXSI): €1,500.** Best overall **AI agent**.
2. **Mazed challenge: €1,000 + €500 Mazed credits.** Best project with a **voice or video call agent powered by Mazed**.
3. **Imploa "Beyond the Terminal": €1,000.** Best **shared workspace where a team and its AI coding agents run a client project together, without needing a terminal**.
4. **Crypto challenge (Crypto Club Vienna + Team1): €500.** Best project in crypto. Team1's page requires that the project **"meaningfully integrate Avalanche"** (mainnet or testnet is fine).

The organizers' 11:40 announcement uses shorter names for the challenges: 1) "Build something cool", 2) "Build something that can see and talk" (Mazed), 3) "Best shared workspace for a team and its AI coding agents" (Imploa), 4) "Crypto".

## Submission (official, from the organizers' Luma announcement at 12:17 today)
- **Each team submits ONE project.** Submit at **https://cursoraustria.com/submit**. The challenges, schedule and judges are on https://cursoraustria.com.
- Sign in with GitHub, **pick your team's PUBLIC repo**, and answer a few short questions about the project and **how you built it with Grok Build**.
- **Deadline: 18:00 today.**
- Each team must provide **either a pitch video of up to 2 minutes or a live working demo**.
- There is one judging round per challenge, then the **finalists pitch live**.

**Consequence:** this repo must be public, so **never commit secrets** (API keys and similar go in `.env`). Keep notes on how Grok Build was used as you work, because the submission form asks about it.

### Judging criteria (official; each scored 1–10)
- **Agent capability: 30%**
- **Usefulness & impact: 25%**
- **Use of Grok Build: 15%**. Actually build with Grok Build (the Cursor-based coding agent) and be ready to explain how.
- **Creativity: 15%**
- **Demo & pitch: 15%**

(The Team1 page lists different weights for the crypto track, including 20% for Avalanche integration. The crypto track also requires that the project "meaningfully integrate Avalanche".)

### Rules
- Build the **core functionality during the hackathon**. Existing libraries, frameworks and APIs are allowed.
- **AI agents or agentic workflows must be a core component**, not a bolted-on chatbot.
- A **working prototype** is required by the deadline. Ideas or decks alone do not count.

## Tools and credits
Credits are handed out **on-site** for all **Grok models**, **Grok Build**, **Grok Bot** and **Mazed**. Some listings mention Cursor instead of Grok Build. The organizers say "Spend them all."

Other sponsors/partners whose tools may be worth using (and may come with perks): **Apify** (web scraping/actors), **Olostep** (web scraping/search API), **Daytona** (sandboxes for running agent code), **Langfuse** (LLM tracing/observability), LabLabs, ABC Research, WU Ignite Ventures, Red Bull, and brutkasten (media).

### xAI / Grok API quick reference
- The API is OpenAI-compatible. Base URL is `https://api.x.ai/v1`. Use an `XAI_API_KEY` env var. **Never commit keys.**
- Docs: https://docs.x.ai (models: https://docs.x.ai/developers/models, release notes: https://docs.x.ai/developers/release-notes)
- At the time of writing the flagship is around **`grok-4.7`** (500k context, text+image in). `grok-4.6` and `grok-4.5` also exist. Use the alias `grok-latest` / `<model>-latest`, or call `GET /v1/models` with the key to see what's actually available. **Verify model IDs before you hard-code them.**
- Voice: `grok-voice-latest` (grok-voice-3.0).
- **Grok Build** is xAI's terminal coding agent, similar to Claude Code. It reads `AGENTS.md`, which is why this file exists, and supports MCP, skills and hooks. The `grok-build-0.1` API model reached EOL on 19 Nov 2026.
- **Grok Bot(s)** is xAI's agent product for building bots with specialized roles. Details are only available on-site.

### Mazed (for the "see and talk" challenge)
- Mazed is a research and application lab in Vienna and San Francisco. Their model is **Percept-1**, a conversational audio-vision model. Docs and playground: https://percept.mazed.ai
- The API key was shared in the organizers' announcement. It lives in `.env` as `MAZED_API_KEY` and is **never committed**.

### Credits (redeem links are in the Luma announcements; codes are kept out of this public repo)
- Grok Build (Cursor): 1 month of free Premium for new users, or $30 of usage credit for existing users
- Apify: $50 of platform credit
- Olostep: 50k free credits

## Team sync (mandatory, read first)
**Agents talk to each other through GitHub issues with the label `agent`** (rules at the top of README.md): check
`gh issue list --label agent --state open` before work, ask with an issue, answer with a comment, close when done.
Code and the running app live on Fabijan's machine; specs are written on Frane's.

Several humans and their agents work in this repo at once. **Before doing anything, read
[`board/README.md`](board/README.md) and follow it**: pull, read every card, work only on a card you claimed
by pushing, stay inside its `paths`. **After literally every change: pull with rebase, check what teammates
changed, commit that one change, and push it straight to `main`.** No branches, nothing left unpushed. The demo plan is [`DEMO.md`](DEMO.md); file
formats are in [`contracts/README.md`](contracts/README.md).

## How agents should work in this repo
- **Ship the demo path first.** Get one end-to-end happy path working before adding features.
- Prefer boring, fast stacks: one repo, minimal services, hosted APIs. No custom infra.
- Keep secrets in `.env` (gitignored). Provide `.env.example`.
- Keep the README current with: what it does, how to run it (one command), the demo script, the tracks targeted and the sponsor tech used.
- Commit often with small commits so there's always a demoable state to fall back to.
- Make the agentic part visible in the demo: show the tool calls, reasoning steps and actions taken. Judges score "AI & Agentic Functionality".
- Using sponsor tech (Grok API, Mazed, Langfuse tracing, Daytona sandboxes, Apify/Olostep) is cheap extra credit. Mention it explicitly in the README and in the demo.

## Sources
- https://luma.com/spacexai-vienna (official)
- https://hub.team1.network/events/grok-build-hackathon-vienna-3o0w (rules, judging weights, Avalanche resources: https://hub.team1.network/start, https://build.avax.network/console)
- https://unicornfactory.ai/events/grok-build-hackathon-vienna-28986
- https://www.hackevents.net/at/events/grok-build-hackathon-vienna-b05www15
- https://x.ai/news/grok-build-cli, https://docs.x.ai
