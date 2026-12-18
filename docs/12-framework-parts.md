# 12 Framework parts

[Working Title] is plug and play. Each part below is a slot with a contract: what the part must do, whatever tool fills it. A tool fits a slot when it meets the contract and the demo gates in [09](09-demo-specs.md) still pass.

This document has two tables. The first defines the parts. The second lists the tools that could fill each part, and it is the working list for card `E3-framework-parts` on the team board.

## The parts

| # | Part | What it must do | Defined in | Today's instance in this repo |
|---|---|---|---|---|
| 1 | Person bot | One parent agent per human. It acts only with that human's permissions, can start subagents, and reports to its human. | [02](02-person-human-and-agent.md) | Grok, one bot per file in `vault/brokerage/people/` |
| 2 | Delegation channel | Carries a task from one person's bot to another person's bot with a named sender. Puts it on the owner's to-do list and notifies the owner about new, changed and finished tasks. | [03](03-responsibility-and-delegation.md) | Task files in `vault/brokerage/tasks/` plus events |
| 3 | Voice interface | Turns speech into an assignment or a decision for the speaker's own bot, and speaks notifications back. | [05](05-interface-plugin.md) | Mazed Percept-1 over LiveKit (`voice/agent.py`) |
| 4 | Review and approval surface | Shows drafts, alternatives and open questions, by message or generated screen. Lets the human approve, edit or reject, so the approval is clearly theirs. | [05](05-interface-plugin.md) | Dashboard with "Needs you" cards (card B2) |
| 5 | Second brain | Holds what the company knows. A bot takes its facts from here and can say where each fact came from. Keeps a private part and a shared part. | [04](04-company-second-brain.md) | Markdown folder `vault/brokerage/` |
| 6 | Rules in code | Enforces permissions and hard constraints in deterministic code. Treats outside text as data that cannot choose tools, recipients or models. | [04](04-company-second-brain.md) | Contract rule that only `human:*` writes `approval_decided`, and checks inside each tool |
| 7 | Models | A private model for private data and anything derived from it. A cloud model only for data a human approved as public. | [04](04-company-second-brain.md), [09](09-demo-specs.md) | Grok through the xAI API, on synthetic data only |
| 8 | Data connectors | Bring outside data in as read only, dated copies: listing feeds, email, documents. | [04](04-company-second-brain.md), [08](08-pilot-case.md) | A dated copy of the listing feed in `company/listings.xml` |
| 9 | Session log | Records every action by every human, bot and tool in one place the audit can read. | [06](06-session-audit-to-specs.md) | `vault/brokerage/log/events.jsonl` |
| 10 | Audit | Reads the logs later, not live. Finds repeated manual steps, blocked tasks and missing tools, and writes each finding as a spec about the process, never about a person. | [06](06-session-audit-to-specs.md) | Grok reading the event log (card D1) |
| 11 | Shared canvas | One place where specs arrive with enough detail to build from and a status from proposed to shipped. Only admins and authorised employees can open it. | [07](07-shared-canvas.md) | Spec and approval files, shown in the dashboard |
| 12 | Tool builder | The software company's coding agents. They take an approved spec, build the tool, run its eval cases and hand it back for a human to ship. | [07](07-shared-canvas.md) | Grok Build run headless (card C1) |
| 13 | Tool runtime | Runs shipped tools for the bots and logs every call and every exception, so failures return to the audit. | [06](06-session-audit-to-specs.md), [`contracts/`](../contracts/README.md) | `tools/<name>/tool.py` and the runner (card D2) |

Parts 9 to 13 form the loop: tools in use produce logs, the audit turns logs into specs, and the builder turns specs into the next version of the tools.

## Tools that can fill each part

The rows below are a starting list. The names come from the market overview in the [README](../README.md), from the event sponsors and from today's instance. A row with "no" under Checked is a name to look at, not a claim that the tool fits.

For every tool, record:

- **Link** to the page that proves the claim, preferably the developer docs.
- **Connects by**: API, SDK, MCP server, ready connector, webhook or file sync.
- **Data hosted**: EU, US, self hosted or unknown. This decides whether the tool may touch private data.
- **Cost**: free tier, hackathon credits or paid.
- **Checked**: "no", "read" (docs read) or "tried" (we ran it).

| Part | Tool | Link | Connects by | Data hosted | Cost | Checked |
|---|---|---|---|---|---|---|
| 1 Person bot | Grok Bot | | | | hackathon credits | no |
| 1 Person bot | Pi harness | | | | | no |
| 1 Person bot | Claude Code | | | | | no |
| 1 Person bot | OpenAI Codex | | | | | no |
| 2 Delegation channel | Slack | | | | | no |
| 2 Delegation channel | WhatsApp Business | | | | | no |
| 2 Delegation channel | Telegram | | | | | no |
| 2 Delegation channel | Linear | | | | | no |
| 3 Voice interface | Mazed Percept-1 | https://percept.mazed.ai | LiveKit agent | | hackathon credits | tried |
| 3 Voice interface | Grok voice | https://docs.x.ai | | | hackathon credits | no |
| 3 Voice interface | ElevenLabs | | | | | no |
| 4 Review and approval surface | CopilotKit / AG-UI | | | | | no |
| 4 Review and approval surface | v0 | | | | | no |
| 4 Review and approval surface | Retool | | | | | no |
| 4 Review and approval surface | Lovable | | | | | no |
| 5 Second brain | Markdown folder (Obsidian) | | file sync | self hosted | free | tried |
| 5 Second brain | Google Drive | | | | | no |
| 5 Second brain | Notion | | | | | no |
| 6 Rules in code | none listed yet | | | | | no |
| 7 Models | Grok (xAI API) | https://docs.x.ai | API | | hackathon credits | tried |
| 7 Models | EU hosted private model, to find | | | | | no |
| 8 Data connectors | Apify | | | | hackathon credits | no |
| 8 Data connectors | Olostep | | | | hackathon credits | no |
| 9 Session log | JSONL event file | [`contracts/`](../contracts/README.md) | file | self hosted | free | tried |
| 9 Session log | Langfuse | | | | | no |
| 10 Audit | none listed yet | | | | | no |
| 11 Shared canvas | GitHub Issues | | | | | no |
| 11 Shared canvas | Linear | | | | | no |
| 11 Shared canvas | Notion | | | | | no |
| 11 Shared canvas | AWS Kiro | | | | | no |
| 12 Tool builder | Grok Build | | CLI, headless | | hackathon credits | no |
| 12 Tool builder | Cursor | | | | | no |
| 12 Tool builder | Claude Code | | | | | no |
| 12 Tool builder | OpenAI Codex | | | | | no |
| 12 Tool builder | Devin | | | | | no |
| 12 Tool builder | Factory | | | | | no |
| 12 Tool builder | Conductor | | | | | no |
| 12 Tool builder | HumanLayer | | | | | no |
| 12 Tool builder | T3 Code | | | | | no |
| 13 Tool runtime | Daytona | | | | | no |
| 13 Tool runtime | n8n | | | | | no |
| 13 Tool runtime | MCP servers | | | | | no |

## Open points

- Part 5: today's instance is a markdown folder. Google Drive has been proposed as the second brain for the pilot, and it is listed above as a candidate until someone checks how bots would read it and keep the private part private.
- Part 1: it is not settled whether Grok Bot can be driven by a program, with one bot per employee under one company account.
- Parts 6 and 10 have no candidate tools yet. They may stay as code we write, and the list should say so if nothing fits.
