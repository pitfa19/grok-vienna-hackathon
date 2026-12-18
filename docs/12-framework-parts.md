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
| 1 Person bot | Grok API, function calling (one loop per person) | https://docs.x.ai | API (OpenAI compatible) | US | hackathon credits | tried (`grok-4.7` returns tool calls) |
| 1 Person bot | Grok Bot | https://x.ai/news/introducing-grok-bot | own cloud computer, signs into apps; no public API found | US | subscription | read |
| 1 Person bot | Pi harness | https://github.com/badlogic/pi-mono | npm SDK + CLI (`pi-agent-core`) | self hosted | free (MIT) | read |
| 1 Person bot | Letta (stateful agents, built-in approvals) | https://docs.letta.com/guides/agents/human-in-the-loop | API, SDK | self hosted or cloud | free tier | read |
| 1 Person bot | Claude Code / Claude Agent SDK | https://docs.anthropic.com | CLI headless, SDK | US | paid | no |
| 1 Person bot | OpenAI Codex / Agents SDK | https://openai.github.io/openai-agents-python/ | CLI, SDK | US | paid | no |
| 2 Delegation channel | Task files + events (contracts) | [`contracts/`](../contracts/README.md) | file | self hosted | free | tried |
| 2 Delegation channel | Slack | https://api.slack.com | Bot API, webhooks, Block Kit buttons | US (EU residency on paid plans) | free tier | no |
| 2 Delegation channel | Telegram Bot API | https://core.telegram.org/bots/api | HTTP API, webhooks | unknown | free | no |
| 2 Delegation channel | WhatsApp Business Cloud API | https://developers.facebook.com/docs/whatsapp/cloud-api | HTTP API, webhooks | US | paid per conversation | no |
| 2 Delegation channel | Linear | https://developers.linear.app | GraphQL API, webhooks | US | free tier | no |
| 3 Voice interface | Mazed Percept-1 | https://percept.mazed.ai | LiveKit agent plugin, `@function_tool` | unknown (beta) | hackathon credits | tried (`voice/agent.py`) |
| 3 Voice interface | LiveKit Agents (transport for any voice model) | https://docs.livekit.io/agents/ | SDK, WebRTC | EU region available (team uses Frankfurt) | free tier | tried |
| 3 Voice interface | Grok voice (`grok-voice-latest`) | https://docs.x.ai | API | US | hackathon credits | no |
| 3 Voice interface | ElevenLabs Agents | https://elevenlabs.io/docs | API, SDK, widget | US / EU | free tier | no |
| 4 Review and approval surface | Own dashboard, "Needs you" cards (card B2) | [`board/B2-dashboard.md`](../board/B2-dashboard.md) | file + SSE | self hosted | free | no (in build) |
| 4 Review and approval surface | CopilotKit / AG-UI protocol | https://github.com/ag-ui-protocol/ag-ui | open event protocol, interrupts for human input, React/Vue clients | self hosted | free (open source) | read |
| 4 Review and approval surface | HumanLayer | https://pypi.org/project/humanlayer/ | SDK decorator `require_approval`, Slack/email/SMS | cloud | free tier | read |
| 4 Review and approval surface | n8n human-in-the-loop for tools | https://docs.n8n.io/advanced-ai/human-in-the-loop-tools/ | workflow node, Slack / chat approval | self hosted or cloud (EU) | free self hosted | read |
| 4 Review and approval surface | Retool / v0 / Lovable | https://retool.com | low-code or generated app UI | US | free tier | no |
| 5 Second brain | Markdown folder (Obsidian) | https://obsidian.md | file sync | self hosted | free | tried |
| 5 Second brain | Nextcloud (EU self hosted files) | https://nextcloud.com | WebDAV, API | self hosted / EU | free self hosted | no |
| 5 Second brain | Google Drive | https://developers.google.com/drive | API, MCP connector | US / EU (Workspace data regions) | free tier | no |
| 5 Second brain | Notion | https://developers.notion.com | API, MCP server | US | free tier | no |
| 6 Rules in code | Plain Python checks in each tool and the server | [`contracts/`](../contracts/README.md) | in process | self hosted | free | tried (approval rule in `voice/`) |
| 6 Rules in code | Cerbos | https://cerbos.dev/features-benefits-and-use-cases/agentic-authorization | self-hosted policy service, MCP integration, decisions logged with policy version | self hosted | free (open source) | read |
| 6 Rules in code | Permit.io | https://docs.permit.io/permit-mcp-gateway/human-in-the-loop | SaaS control plane + self-hosted PDP; agent templates; human-in-the-loop gateway | self hosted PDP | free tier | read |
| 6 Rules in code | Oso | https://www.osohq.com/docs | HTTP API + SDKs, Polar policies | Oso Cloud; Enterprise: on-prem or custom residency | free Developer plan, paid tiers | read |
| 6 Rules in code | Open Policy Agent | https://www.openpolicyagent.org/docs | REST API server, Go library, CLI (Rego); sidecar via Envoy | self hosted | free (Apache 2.0) | read |
| 6 Rules in code | NeMo Guardrails (untrusted input, injection checks) | https://docs.nvidia.com/nemo/guardrails/latest/index.html | Python SDK, own server, LangChain | self hosted | free (open source) | read |
| 6 Rules in code | Guardrails AI (input/output validators) | https://github.com/guardrails-ai/guardrails | Python SDK, Hub validators, server | self hosted | free (Apache 2.0) | read (README; docs pages 404) |
| 7 Models | Grok (xAI API) | https://docs.x.ai | API | US | hackathon credits | tried |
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
| 10 Audit | Grok reasoning model over `events.jsonl` (card D1) | https://docs.x.ai | API | US | hackathon credits | no (in build) |
| 10 Audit | LiteLLM Lens (parallel reviewer agents find failure patterns) | https://docs.litellm.ai/blog/lens-failure-patterns | open source, reads traces | self hosted | free | read |
| 10 Audit | Strands Evals failure detection | https://aws.amazon.com/blogs/machine-learning/ai-agent-failure-detection-and-root-cause-analysis-with-strands-evals/ | SDK, LLM detectors over traces, evidence + confidence | self hosted / AWS | free SDK | read |
| 10 Audit | Insights Generator (method, corpus-level trace diagnosis) | https://arxiv.org/abs/2605.21347 | research method to copy | n/a | n/a | read |
| 10 Audit | Langfuse LLM-as-a-judge evaluators | https://langfuse.com/docs | runs evaluators over stored traces | EU cloud or self hosted | free tier | no |
| 11 Shared canvas | Spec + approval files shown in the dashboard | [`contracts/`](../contracts/README.md) | file | self hosted | free | no (in build) |
| 11 Shared canvas | GitHub Issues / Projects | https://docs.github.com/en/issues | API, `gh` CLI, coding agents read issues directly | US | free | no |
| 11 Shared canvas | Linear | https://developers.linear.app | API, agent integrations | US | free tier | no |
| 11 Shared canvas | Notion | https://developers.notion.com | API, MCP | US | free tier | no |
| 11 Shared canvas | AWS Kiro (spec-driven) | https://kiro.dev | IDE, specs as files | US | free tier | no |
| 12 Tool builder | Grok Build | https://x.ai/news/grok-build-cli | CLI headless: `grok -p … --always-approve --output-format streaming-json` (npm `@xai-official/grok` 1.0.112) | US | hackathon credits | read |
| 12 Tool builder | Claude Code | https://docs.anthropic.com | CLI headless `claude -p`, SDK | US | paid | tried (team builds this repo with it) |
| 12 Tool builder | T3 Code | https://t3.codes | orchestrates coding agents in threads/worktrees | local | free | tried (team uses it today) |
| 12 Tool builder | Cursor background agents | https://docs.cursor.com | IDE, API | US | paid | no |
| 12 Tool builder | OpenAI Codex | https://openai.com/codex | CLI, cloud tasks | US | paid | no |
| 12 Tool builder | Devin / Factory / Conductor | https://devin.ai | cloud agents from tickets | US | paid | no |
| 13 Tool runtime | Python runner, `tools/<name>/tool.py` (card D2) | [`contracts/`](../contracts/README.md) | in process | self hosted | free | no (in build) |
| 13 Tool runtime | Daytona | https://www.daytona.io/docs/en/regions-and-runners | SDK, sandbox per run, `eu` target | EU (Frankfurt) or US | sponsor credits | read |
| 13 Tool runtime | E2B | https://docs.e2b.dev/faq/eu-region | SDK, sandboxes; shared EU cluster | US / EU | free tier | read |
| 13 Tool runtime | Modal Sandboxes | https://modal.com/docs/guide/data-residency | SDK, selectable region | US / EU | free tier | read |
| 13 Tool runtime | MCP servers | https://modelcontextprotocol.io | MCP: tools exposed to any bot | any | free | no |
| 13 Tool runtime | n8n | https://docs.n8n.io | workflows as tools, logs each run | self hosted or cloud | free self hosted | read |

### Picks for today's instance (and the pilot)

| Part | Demo today | Pilot (private data, EU) |
|---|---|---|
| 1 Person bot | Grok API tool loop, one per person (Grok Bot has no public API we could find) | Same, or Pi / Letta self hosted |
| 2 Delegation | Task files + events | Add Slack or WhatsApp as the channel people already use |
| 3 Voice | Percept-1 on LiveKit (EU region) | Same |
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
- Part 1: we found no official public Grok Bot API (only third-party claims and a Cursor forum thread), so today's person bots use the Grok API directly. Ask xAI on site.
- Parts 6 and 10 now have candidates (Cerbos, Permit.io, Oso; Lens, Strands Evals). For the demo both stay as code we write.
