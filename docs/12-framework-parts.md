# 12 Framework parts

[Working Title] is plug and play. Each part below is a slot with a contract: what the part must do, whatever tool fills it. A tool fits a slot when it meets the contract and the demo gates in [09](09-demo-specs.md) still pass.

This document has two tables. The first defines the parts. The second lists the tools that could fill each part, and it is the working list for card `E3-framework-parts` on the team board.

## The parts

| # | Part | What it must do | Defined in | Today's instance in this repo |
|---|---|---|---|---|
| 1 | Person bot | One parent agent per human. It acts only with that human's permissions, can start subagents, and reports to its human. | [02](02-person-human-and-agent.md) | Grok, one bot per file in `vault/brokerage/people/` |
| 2 | Delegation channel | Carries a task from one person's bot to another person's bot with a named sender. Puts it on the owner's to-do list and notifies the owner about new, changed and finished tasks. | [03](03-responsibility-and-delegation.md) | Task files in `vault/brokerage/tasks/` plus events |
| 3 | Voice interface | Turns speech into an assignment or a decision for the speaker's own bot, and speaks notifications back. | [05](05-interface-plugin.md) | Not in today's demo (dropped 16:21; the director assigns and approves by click in the dashboard). A working Percept-1 agent was tried in `voice/agent.py` |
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
| 1 Person bot | Grok API, function calling (one loop per person) | https://docs.grok.com | API (OpenAI compatible; `api.x.ai` still answers, docs now say `api.grok.com`) | US (only US regional endpoint listed) | hackathon credits | tried (`grok-4.7` returns tool calls) |
| 1 Person bot | Grok Bot | https://docs.grok.com/grok-bot/teams-and-enterprises | no chat API/SDK. In: routine webhook (`POST` + Bearer key, returns 200 = started, no result), Bot email, Slack/Teams/Linear/GitHub triggers, schedules. Out: calls our own MCP server (Streamable HTTP, Bearer/OAuth) to read/write our files. Bots can message each other (product feature, no API) | cloud microVM per user; residency only by Enterprise commitment | included in Grok Build / Teams / Enterprise and X Premium+; hackathon credits | read |
| 1 Person bot | Pi harness | https://github.com/badlogic/pi-mono | npm SDK + CLI (`pi-agent-core`) | self hosted | free (MIT) | read |
| 1 Person bot | Letta (stateful agents, built-in approvals) | https://docs.letta.com | SDK, MCP, self-hosted server or Letta Cloud | self hosted or cloud (region unknown) | free (Apache 2.0) | read |
| 1 Person bot | Claude Agent SDK / Claude Code headless | https://code.claude.com/docs/en/agent-sdk/overview | Python/TS SDK, `claude -p --output-format json`, MCP, hooks, subagents | US (Anthropic API) | per token | read |
| 1 Person bot | OpenAI Agents SDK | https://openai.github.io/openai-agents-python/ | Python SDK, MCP, other providers via LiteLLM | wherever you run it; model calls to provider | free SDK, per token | read |
| 2 Delegation channel | Task files + events (contracts) | [`contracts/`](../contracts/README.md) | file | self hosted | free | tried |
| 2 Delegation channel | Slack | https://docs.slack.dev | Web API, Events API, Socket Mode, Bolt SDK | US; EU residency (Frankfurt, Paris, ...) only on Business+ / Enterprise | free API | read |
| 2 Delegation channel | Telegram Bot API | https://core.telegram.org/bots/api | HTTPS API, long polling or webhook; self-hostable Bot API server | Telegram servers, not stated | free | read |
| 2 Delegation channel | WhatsApp Business Cloud API | https://developers.facebook.com/docs/whatsapp/cloud-api | Graph API + webhooks | Meta; optional storage at rest in DE | paid per message | read |
| 2 Delegation channel | Linear | https://linear.app/developers | GraphQL API, TS SDK, webhooks, MCP `https://mcp.linear.app/mcp` | US | free plan includes API | read |
| 3 Voice interface | Mazed Percept-1 | https://percept.mazed.ai | LiveKit agent plugin, `@function_tool` | not stated (beta) | hackathon credits | tried (`voice/agent.py`) |
| 3 Voice interface | LiveKit Agents (transport for any voice model) | https://docs.livekit.io/agents/ | Python/Node SDK, WebRTC, telephony | self hosted or LiveKit Cloud; region pinning only on Scale / Enterprise | free (Apache 2.0), cloud free tier 1,000 agent min/mo | tried |
| 3 Voice interface | Grok voice (`grok-voice-latest`) | https://docs.grok.com/docs/guides/voice | Realtime WebSocket, REST TTS / STT | global; EU residency option mentioned, region not named | $0.08/min; hackathon credits | read |
| 3 Voice interface | ElevenLabs Agents | https://elevenlabs.io/docs/agents-platform/overview | WebSocket, WebRTC, SDKs, widget, SIP, MCP | US; EU residency Enterprise only | free 15 min, then $0.08/min | read |
| 4 Review and approval surface | Own dashboard, "Needs you" cards (card B2) | [`board/B2-dashboard.md`](../board/B2-dashboard.md) | file + SSE | self hosted | free | no (in build) |
| 4 Review and approval surface | CopilotKit / AG-UI protocol | https://github.com/ag-ui-protocol/ag-ui | open event protocol, interrupts for human input, React/Vue clients | self hosted | free (open source) | read |
| 4 Review and approval surface | HumanLayer | https://pypi.org/project/humanlayer/ | SDK decorator `require_approval`, Slack/email/SMS | cloud | free tier | read |
| 4 Review and approval surface | n8n human-in-the-loop for tools | https://docs.n8n.io/advanced-ai/human-in-the-loop-tools/ | workflow node, Slack / chat approval | self hosted or cloud | free self hosted | read |
| 4 Review and approval surface | Slack Block Kit approval buttons | https://docs.slack.dev/interactivity/handling-user-interaction | `block_actions` POST, answer within 3 s, update message | as Slack | free API | read |
| 4 Review and approval surface | Retool | https://docs.retool.com | REST / DB resources, Workflows | US (us-west-2); EU only self hosted (Enterprise) | free up to 5 users | read |
| 4 Review and approval surface | v0 / Lovable (generated apps) | https://v0.app/docs | prompt to code, Git sync, Lovable MCP | Vercel / not stated; Lovable offers EU inference | free start, then credits | read |
| 5 Second brain | Markdown folder (Obsidian) | https://obsidian.md/help/data-storage | plain Markdown files in a local vault; any file sync (Git, Dropbox) | self hosted / local | app free, Sync paid | tried |
| 5 Second brain | Nextcloud (EU self hosted files) | https://docs.nextcloud.com/server/latest/developer_manual/client_apis/WebDAV/basic.html | WebDAV, OCS API | self hosted (EU if you choose) | free (open source) | read |
| 5 Second brain | Google Drive | https://developers.google.com/workspace/drive/api/guides/about-sdk | REST API, Workspace Events | Google; Workspace data regions (Europe) on Business Standard+ | not stated | read |
| 5 Second brain | Notion (API + MCP) | https://developers.notion.com | REST API, JS SDK, hosted MCP `https://mcp.notion.com/mcp` | not stated (US by default) | MCP on all plans | read |
| 6 Rules in code | Plain Python checks in each tool and the server | [`contracts/`](../contracts/README.md) | in process | self hosted | free | tried (only humans write `approval_decided`) |
| 6 Rules in code | Cerbos | https://cerbos.dev/features-benefits-and-use-cases/agentic-authorization | self-hosted policy service, MCP integration, decisions logged with policy version | self hosted | free (open source) | read |
| 6 Rules in code | Permit.io | https://docs.permit.io/permit-mcp-gateway/human-in-the-loop | SaaS control plane + self-hosted PDP; agent templates; human-in-the-loop gateway | self hosted PDP | free tier | read |
| 6 Rules in code | Oso | https://www.osohq.com/docs | HTTP API + SDKs, Polar policies | Oso Cloud; Enterprise: on-prem or custom residency | free Developer plan, paid tiers | read |
| 6 Rules in code | Open Policy Agent | https://www.openpolicyagent.org/docs | REST API server, Go library, CLI (Rego); sidecar via Envoy | self hosted | free (Apache 2.0) | read |
| 6 Rules in code | NeMo Guardrails (untrusted input, injection checks) | https://docs.nvidia.com/nemo/guardrails/latest/index.html | Python SDK, own server, LangChain | self hosted | free (open source) | read |
| 6 Rules in code | Guardrails AI (input/output validators) | https://github.com/guardrails-ai/guardrails | Python SDK, Hub validators, server | self hosted | free (Apache 2.0) | read (README; docs pages 404) |
| 7 Models | Grok (xAI API) | https://docs.grok.com | API | US | hackathon credits | tried |
| 7 Models | Mistral (La Plateforme / Studio) | https://docs.mistral.ai | API, Python/TS SDKs; EU endpoint `api.eu.mistral.ai` | EU; zero retention on request, case by case | free plan, then per token | read |
| 7 Models | Scaleway Generative APIs | https://www.scaleway.com/en/docs/generative-apis/ | OpenAI-compatible API | EU (Paris only); prompts not stored | per token | no (site blocked fetches; facts from search snippets) |
| 7 Models | IONOS AI Model Hub | https://docs.ionos.com/cloud/ai/ai-model-hub | OpenAI-compatible API | German provider; hosting not stated on docs page | paid | no (docs opened, hosting and cost unconfirmed) |
| 7 Models | OVHcloud AI Endpoints | https://www.ovhcloud.com/en/public-cloud/ai-endpoints/ | OpenAI-compatible API | EU; docs say user data not stored | per token, free playground | read |
| 7 Models | Ollama (on-prem) | https://docs.ollama.com | local REST API, OpenAI-compatible | self hosted | free (MIT) | read |
| 8 Data connectors | Apify | https://docs.apify.com/api/v2 | REST API, Python/Node clients, webhooks, MCP (https://mcp.apify.com) | not stated | hackathon credits | tried |
| 8 Data connectors | Olostep | https://docs.olostep.com | REST API, Python/Node SDKs, MCP, CLI | not stated; sample output stored in AWS us-east-1 (US) | hackathon credits | tried |
| 8 Data connectors | n8n | https://docs.n8n.io/integrations/ | built-in nodes, HTTP node, MCP | self hosted or n8n Cloud | free self hosted (fair-code), cloud paid | read |
| 8 Data connectors | Composio | https://docs.composio.dev | Python/TS SDKs, MCP URL per session, REST | cloud; Enterprise self host / VPC | free (10k tool calls/mo), paid tiers | read |
| 9 Session log | JSONL event file | [`contracts/`](../contracts/README.md) | file | self hosted | free | tried |
| 9 Session log | Langfuse | https://langfuse.com/docs | SDKs, native OpenTelemetry | EU cloud (AWS Ireland), US, or self hosted | free self hosted (MIT), cloud paid tiers; sponsor | read |
| 9 Session log | Arize Phoenix | https://arize.com/docs/phoenix | OpenTelemetry / OpenInference, single container | self hosted | free (Elastic License 2.0) | read |
| 9 Session log | OpenTelemetry GenAI conventions | https://github.com/open-telemetry/semantic-conventions-genai | standard for agent and LLM spans | any | free | read |
| 10 Audit | Grok reasoning model over `events.jsonl` (card D1) | https://docs.grok.com | API | US | hackathon credits | no (in build) |
| 10 Audit | Langfuse LLM-as-a-judge | https://langfuse.com/docs/evaluation/evaluation-methods/llm-as-a-judge | web app, Public API, MCP; runs evaluators over stored traces | EU (Ireland), US, JP or self hosted | free self hosted; judge calls ~$0.01-0.10 | read |
| 10 Audit | LiteLLM Lens (parallel reviewer agents find failure patterns) | https://docs.litellm.ai/docs/proxy/lens | on LiteLLM gateway or standalone Docker, SQL / tracing API | self hosted (own ClickHouse) | beta, early access | read |
| 10 Audit | PM4Py (process mining on event logs) | https://processintelligence.solutions/pm4py/ | Python library | self hosted | free (AGPL-3.0) | read |
| 10 Audit | Strands Evals failure detection | https://aws.amazon.com/blogs/machine-learning/ai-agent-failure-detection-and-root-cause-analysis-with-strands-evals/ | SDK, LLM detectors over traces, evidence + confidence | self hosted / AWS | free SDK | read |
| 10 Audit | Insights Generator (method, corpus-level trace diagnosis) | https://arxiv.org/abs/2605.21347 | research method to copy | n/a | n/a | read |
| 10 Audit | Celonis | https://docs.celonis.com | not verified (docs behind sign-in) | unknown | enterprise | no |
| 11 Shared canvas | Spec + approval files shown in the dashboard | [`contracts/`](../contracts/README.md) | file | self hosted | free | no (in build) |
| 11 Shared canvas | GitHub Issues / Projects | https://docs.github.com/en/rest/issues/issues | REST (issues), GraphQL (Projects), `gh` CLI | US | free | read |
| 11 Shared canvas | Linear agents | https://linear.app/developers/agents | OAuth app as agent, GraphQL, agent-session webhooks, MCP | not stated | free to build; agents not billed as users | read |
| 11 Shared canvas | Notion | https://developers.notion.com | REST API, JS SDK, MCP | not stated | not stated | read |
| 11 Shared canvas | AWS Kiro (spec-driven) | https://kiro.dev/docs/ | IDE, CLI with headless mode, MCP, ACP; specs in `.kiro/` | AWS, region not stated | free 50 credits/mo, Pro from $20 | read |
| 12 Tool builder | Grok Build | https://docs.grok.com/build/cli/headless-scripting | CLI headless: `grok -p … --always-approve --output-format streaming-json` (NDJSON); MCP, skills, hooks; npm `@xai-official/grok` 1.0.112 | not stated | hackathon credits | read |
| 12 Tool builder | Claude Code | https://code.claude.com/docs/en/agent-sdk/overview | CLI headless `claude -p`, SDK | US | per token | tried (team builds this repo with it) |
| 12 Tool builder | T3 Code | https://t3.codes/ | desktop app driving Claude Code, Codex, Grok Build, OpenCode with your own logins | local | free (MIT) | tried (team uses it today) |
| 12 Tool builder | Cursor Cloud Agents (ex background agents) | https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints | REST `https://api.cursor.com/v1/agents` | managed cloud VMs or own machines | paid plan | read |
| 12 Tool builder | OpenAI Codex CLI | https://learn.chatgpt.com/docs/codex/cli | CLI, headless `codex exec` | not stated | ChatGPT sign-in | read |
| 12 Tool builder | Devin API | https://docs.devin.ai/api-reference/overview | REST v3, ACP WebSocket | not stated | paid (Teams / Enterprise) | read |
| 12 Tool builder | Factory Droids | https://docs.factory.com | `droid exec` headless, SDK, API, MCP | not stated | not stated | read |
| 12 Tool builder | Conductor | https://www.conductor.build | Mac app running Claude Code / Codex agents in parallel workspaces; no API | local | not stated | read (home page) |
| 13 Tool runtime | Python runner, `tools/<name>/tool.py` (card D2) | [`contracts/`](../contracts/README.md) | in process | self hosted | free | no (in build) |
| 13 Tool runtime | Daytona | https://www.daytona.io/docs/en/regions/ | SDKs (Python, TS, Go, ...), REST; `target="eu"` | EU or US, or own compute | sponsor credits | read |
| 13 Tool runtime | E2B | https://docs.e2b.dev | Python / JS SDK | not stated (shared EU cluster on request) | $100 free credits | read |
| 13 Tool runtime | Modal Sandboxes | https://modal.com/docs/guide/sandbox | Python / JS / Go SDK | selectable region | paid per use | read |
| 13 Tool runtime | MCP servers | https://modelcontextprotocol.io/specification | JSON-RPC 2.0 protocol (spec 2026-07-28) | any | free | read |
| 13 Tool runtime | n8n | https://docs.n8n.io | workflows as tools, logs each run | self hosted or cloud | free self hosted | read |

### Picks for today's instance (and the pilot)

| Part | Demo today | Pilot (private data, EU) |
|---|---|---|
| 1 Person bot | Grok API tool loop, one per person | Grok Bot per employee: webhook in, our MCP server out (see open points); or Pi / Letta self hosted |
| 2 Delegation | Task files + events | Add Slack or WhatsApp as the channel people already use |
| 3 Voice | Not in the demo: clicks in the dashboard (Percept-1 agent tried and kept in `voice/`) | Percept-1 or Grok voice on top of the same approvals |
| 4 Approval surface | Own dashboard cards | AG-UI/CopilotKit for richer gen UI; HumanLayer for approvals in Slack |
| 5 Second brain | Markdown folder | Nextcloud or Google Drive with EU data region |
| 6 Rules in code | Plain Python checks | Cerbos self hosted (every decision logged with policy version) |
| 7 Models | Grok, synthetic data only | Grok for approved public data; Mistral, Scaleway or IONOS (EU) for private data |
| 8 Data connectors | Dated XML copy | n8n or Apify for feeds and email |
| 9 Session log | JSONL | Langfuse EU cloud (sponsor) |
| 10 Audit | Grok over the log | Add a Lens / Strands-style multi-agent reviewer |
| 11 Shared canvas | Spec files in the dashboard | GitHub Issues or Linear, so outside coding agents pick specs up directly |
| 12 Tool builder | Grok Build headless | Same, any coding agent fits |
| 13 Tool runtime | In-process Python runner | Daytona EU sandboxes (sponsor) |

## Open points

- Part 5: today's instance is a markdown folder. Google Drive has been proposed as the second brain for the pilot, and it is listed above as a candidate until someone checks how bots would read it and keep the private part private.
- Part 1, can Grok Bot be the person bot? Researched in xAI's docs (teams-and-enterprises, routine-triggers, mcp, logging-and-audit). **Mostly yes, without a chat API.**
  - One bot per employee: yes. "Grok Bot gives each person on your team standing Bots"; each user gets their own Firecracker microVM (all of one user's bots share it). Bots are personal or shared (Team Bots); each member's chat stays private.
  - Driving it from our code: only inbound. A routine webhook starts a run (fire and forget, 200 = started), plus email-in and Slack/Teams/Linear triggers. No API returns the bot's answer.
  - Getting results back: the bot calls **our MCP server** as a tool (Streamable HTTP, Bearer or OAuth). So the loop is: our server POSTs the task to the bot's webhook, the bot works, the bot writes its result and its events back through our MCP tools into the vault. The vault stays the source of truth and the session log stays ours.
  - Responsibility fit: admins control who has bots, which tools they may use and which actions need human approval (Enforce Auto-Review), SSO via SAML, audit log and per-tool-call Action Recording (Enterprise only).
  - Bot to bot: "Bots can also message each other and share context", but only inside the product; our own delegation channel (part 2) stays the record.
  - Gaps: no published EU region (residency by Enterprise commitment), limits of 50 routines per bot and 200 runs per hour, and whether a bot's Slack message can trigger another bot is not documented.
  - Today's demo keeps the Grok API tool loop (no public URL or Grok Bot seats needed); Grok Bot + our MCP server is the pilot path.
- EU hosting: many tools offer EU data residency only on enterprise plans (Slack Business+, ElevenLabs Enterprise, LiveKit Scale). Daytona (`target="eu"`), Langfuse EU cloud and the EU model providers in part 7 are the ones that offer it directly.
- xAI docs moved from docs.x.ai to docs.grok.com; links here use the new host.
- Parts 6 and 10 now have candidates (Cerbos, Permit.io, Oso; Lens, Strands Evals). For the demo both stay as code we write.
