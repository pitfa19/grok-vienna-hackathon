# Imploa options: see the agents, approve the actions

Research only. Written 18 Dec 2026, about 13:30–14:15 CET, for the Imploa track at Grok Build Hackathon Vienna. No sign-ups, no installs, no commits. Anything not opened in a primary page this session is marked **unverified**.

## What Imploa actually is

[Imploa AI GmbH](https://imploa.ai/) (Maxim-Gorkij-Straße 5, 79111 Freiburg) is an implementation partner for family companies and mid-market firms in DACH. They put agents into phone, email, documents and back office, then stay on to run them. Their own FAQ says the platform sits in Frankfurt, the models run in the EU, every customer gets a processing agreement, and it is marked when an agent is the one speaking or writing.

Founders [Jannek Drexl](https://de.linkedin.com/posts/jannekdrexl_big-news-wir-sind-hauptsponsor-beim-spacexai-activity-7536716402548875264-ZHkh) and [Achilleas Summa](https://www.linkedin.com/posts/achilleas-summa-90b6242b5_imploa-ai-is-sponsoring-the-spacex-hackathon-activity-7536716360580771840-gURd) (WU Vienna, previously Venture Lab) won the 2025 Salzburg tourism hackathon with a hotel-booking agent inside ChatGPT. They are a main sponsor here and put up €1,000.

The public prize line, on [Luma](https://luma.com/spacexai-vienna), is: the best **shared workspace where a team and its AI coding agents run a client project together, with no terminal**. Their 10 Dec LinkedIn posts said the theme would come later, so the extra line we were given on site ("teams don't know what their agents are doing") was **not found as a published quote**. Treat it as the brief, not as a webpage.

That audience is the wedge. Multica, Agor, T3 Code, Intent and Ace already give engineers a board. Imploa's buyer is the client who will never open a terminal, and the agency that has to show that client what the agent just did before anything is sent or shipped. EU models and a human approval on the record match their GDPR story. A thinner T3 clone does not.

## Design principles we bring

- Files are the memory: one store with a data layer for agents and a human layer for people.
- Each project has a tool allowlist. Inside it, the agent proceeds. Outside it, the agent waits for a human.
- Agents propose that a card is done. A human accepts. Agents never close a card themselves.
- Earlier in December we smoke-tested [pi](https://pi.dev/) against Scaleway `gemma-4-26b-a4b-it` (OpenAI chat completions), including tool calls. Not re-run today.

## Fifteen existing options

Hackathon column means what we can do before 17:00. "Inspiration" means do not fork.

| Name | Link | What it does | Licence | How you see the agent | How a human approves | By 17:00 |
| --- | --- | --- | --- | --- | --- | --- |
| Multica | [multica.ai](https://multica.ai/) · [repo](https://github.com/multica-ai/multica) | Shared board over the CLIs a team already runs (Claude Code, Codex, Cursor, Pi, Hermes, OpenCode, and others). Issues, squads, autopilots. | Source-available. Their docs call it Apache-2.0 plus extra terms: free to self-host inside one org; hosting it for others needs a commercial licence. | Execution log of tool calls, commands and errors on the issue. Inbox when an agent needs a decision. Cost per run. | Review gate: work lands in review, not on main. Steer a live run by replying. | Inspiration. Closest product to the brief, already shipped. Do not fork the licence into a demo. |
| Agor (Preset) | [agor.live](https://agor.live/) · [repo](https://github.com/preset-io/agor) | Multiplayer spatial board. Each piece of work is a git branch with its own env, session and PR. Claude Code, Codex, Gemini, Copilot, OpenCode, Cursor beta. Cloud open beta Oct 2026. | BSL 1.1, with an extra use grant (read the grant before shipping a fork). | Live cursors, session transcripts, tool output, a card that pulses when a session is waiting. | Per-person permission mode. Shared terminal. Branch-scoped access. | Inspiration. The "client can open the same board" idea is the one to steal. The app is too big to fork today. |
| T3 Code | [t3.codes](https://t3.codes/) · [repo](https://github.com/pingdotgg/t3code) | Control plane for harnesses already on the machine, including Grok Build. Threads, worktrees, delegation, phone approvals. | Open source. **Licence file not opened this session.** | Thread transcript, subagent lineage, turn diffs. | Per-thread modes: Supervised, auto-accept edits, auto-review, full access. Subagent approvals show in the parent thread. | We are already inside it. Using it as the demo UI makes the project look like the tool we were given. Steal the permission modes, ship our own room. |
| GitHub Ace | [ace.githubnext.com](https://ace.githubnext.com/) · [repo](https://github.com/githubnext/ace) | GitHub Next experiment. Slack-like channels on your Mac, over Tailscale. People and agents share one conversation and one checkout lane. | MIT, no hosted service. | Shared channel, catch-up summary, agents read the room. | Agent access starts **off**. The host turns it on per channel, which lets teammates run commands on that machine. Not a per-tool approval card. | Inspiration only. Trust model is "your tailnet is the team." Wrong thing to stand up in a library. |
| Slack Code | [slack.com/blog](https://slack.com/blog/news/slack-code-channels-for-agents) | Aug 2026. A code channel spins up when you mention an agent, shows diffs and HTML previews, then archives as an audit log. Partners at launch: Claude, Devin, Copilot, Vercel; ChatGPT "soon." | Proprietary. | Diffs and live previews in the channel, visible to the team, not only the person who started it. | "High-stakes changes can route to a person for approval in the channel." No public schema for that gate. | Cannot build on it today. The archive-as-audit-log is the pattern. |
| Augment Intent | [augmentcode.com](https://www.augmentcode.com/blog/intent-a-workspace-for-agent-orchestration) | Feb 2026, updated Jun 2026. Spec, then a coordinator, implementors in worktrees, then a verifier. Bring your own agent (Claude Code, Codex, OpenCode) or use theirs. | Proprietary. | Living spec that agents update. Isolated workspace with diffs. | You approve the plan before code is written, then review again after the verifier. | Inspiration. "Approve the plan, then approve the result" is a two-beat demo. Do not depend on their app. |
| Coder | [shared workspaces](https://coder.com/blog/shared-workspaces-ga-from-personal-sandboxes-to-secure-team-infrastructure) · [Coder Agents](https://coder.com/docs/coder-agents) | Shared cloud dev environments (GA Apr 2026) plus a self-hosted agent that provisions a workspace and opens a PR as the user who asked. | OSS for the platform; Agents docs describe a self-hosted control plane. Premium gates some sharing policies. **Exact OSS boundary not re-read.** | Audit of who joined a workspace. AI Gateway can sit on model traffic. | Docs example is "agent prepares the workspace, a developer takes over," not a per-tool prompt. Admins set models and tool policy. Sharing a personal workspace shares that person's git credentials. | Too much platform. The line to repeat in the pitch: the agent has the user's permissions and no more. |
| OpenHands Agent Canvas | [github.com/OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | MIT control plane (the agent itself moved to `software-agent-sdk`). Local, Docker, or cloud. Can also drive Claude Code, Codex, Pi, OpenCode. | MIT. | Web conversation and event stream. | Confirmation policy per conversation: never, confirm risky, or always. A third-party review says the default is confirmation **off**. **Default not re-checked in source today.** | Possible SDK, too much surface. If we need a sandbox we will not have time to operate Docker well. |
| Vibe Kanban | [github.com/BloopAI/vibe-kanban](https://github.com/BloopAI/vibe-kanban) | Local web kanban. One workspace per card: branch, terminal, dev server, in-app browser. Many CLIs. | Apache-2.0. Company shut down 10 Apr 2026. Hosted issues and orgs closed ~30 days later. Local app still runs; repo readme says it is sunsetting. | Board plus diff. Inline comments go back to the agent. | Review the diff, then open the PR. Not a live tool-call approval. | `npx` could boot it, but the hosted multiplayer half is dead. Steal the card-starts-a-workspace idea only. |
| Conductor | [conductor.build](https://conductor.build) (product site named by [gitta.io, Oct 2026](https://gitta.io/guides/parallel-coding-agent-tools)) | Mac app. Claude Code, Codex, Cursor, OpenCode, each task in a worktree, review, PR, archive. Cloud microVMs claimed. | Closed. A Jun 2026 Nimbalyst roundup says it is joining Meta. **Not confirmed on a primary page this session.** | Chat, diff, checks, PR. | Plan mode and review-before-merge. In-app per-tool approval is not documented in the comparisons we read. | Mac-only, closed. Skip. |
| Sculptor (Imbue) | [github.com/imbue-ai/sculptor](https://github.com/imbue-ai/sculptor) | Desktop app. Parallel agents in Docker, then Pairing Mode syncs the container to your machine so you review before merge. | MIT, but they warn it is a research preview and they are not taking drive-by patches. | Desktop list of workspaces and a merge review. | Changes stay in the container until you pair or merge. | Docker on a hackathon wifi is a demo risk. The isolation story is good pitch material, not our architecture. |
| Claude Squad | [github.com/smtg-ai/claude-squad](https://github.com/smtg-ai/claude-squad) | Terminal UI. tmux plus a worktree per agent. | AGPL-3.0. | You attach to a session. Nothing badges "this one is waiting" (crystl's claim, Oct 2026). | Diff review before apply. `--autoyes` approves prompts globally. | It is a terminal. That fails the challenge sentence. AGPL is a bad licence to extend in public. |
| Crystal / crystl | [Crystal deprecated](https://www.macsuite.app/alternatives/vibe-kanban-alternatives) · [crystl.dev](https://crystl.dev/blog/desktop-app-gui-multiple-claude-code-sessions/) | Crystal (the worktree GUI) was deprecated Feb 2026 in favour of Nimbalyst, per MacSuite. **crystl** is a different Mac app. | crystl is their own product; licence not stated in the post. Treat the feature list as vendor copy. | Project rail with a badge that heats up as an approval sits. | One approval card for the tool, the directory and the session. They claim Claude Code, Codex, Kimi, OpenCode, goose and Copilot CLI. | Do not install it. Copy the card: tool name, path, session, allow, deny. |
| Langfuse | [langfuse.com](https://langfuse.com/resources/engineering/coding-agent-tracing) | Traces for Claude Code, Codex, Copilot, Cursor, OpenCode, Augment, via hooks or OpenTelemetry. Sponsor of this event. | Open core (self-host) plus cloud. **Licence not re-read.** | Generations, tool spans, cost. Hook traces miss the assembled system prompt, and a developer can turn the hook off. | None. It records. It does not approve. | Optional extra credit if the happy path already works. A trace UI alone loses to a workspace. |
| Obsidian + plugins | [Copilot](https://community.obsidian.md/plugins/copilot) · [Local REST API](https://agentpedia.codes/blog/obsidian-ai-plugins-mcp-claude-code-guide) · [hermes-kanban](https://github.com/GumbyEnder/hermes-kanban) | The vault is the shared readable store. Copilot v4 runs OpenCode, Claude Code or Codex inside the app. Local REST API (MIT, 5.6.0) serves MCP at `https://127.0.0.1:27124/mcp/`. hermes-kanban writes kanban markdown and can require a confirm modal. | Mixed. Copilot is a community plugin (check its listing). hermes-kanban is a small GitHub plugin, default trust mode `confirm`. | The note diff is the activity. Kanban columns are the status. There is no standard "agent is typing" view. | Checkbox, frontmatter, or the plugin's modal. hermes-kanban's `confirm` mode prompts on writes. Native Hermes mode in that plugin is still read-only. | Fragile as the demo UI (judges may not have Obsidian). Strong as the file format. Do not adopt hermes-kanban: it is Hermes-specific and it binds port 27124, which Local REST API also uses. |

Also looked at and left out of the table: Smart Connections (embeddings, no official MCP; community servers are uneven, [write-up Feb 2026](https://3sztof.github.io/posts/obsidian-smart-connections-mcp/)), MCPVault (file-based, `--read-only`, [roundup Oct 2026](https://ivgraph.com/journal/obsidian-claude/)), JSON Canvas (a file of nodes and edges Obsidian can draw; fine as an export, not a live multiplayer graph unless the app is open and polling).

## Approval and trace primitives worth copying, not adopting

Implementing a protocol today is how we miss 17:00. Copy the behaviour.

| Primitive | What to copy | Why not the whole thing |
| --- | --- | --- |
| [AG-UI interrupts](https://github.com/ag-ui-protocol/ag-ui/blob/main/docs/concepts/interrupts.mdx) | A run ends with an interrupt id. The next run on the same thread carries `approved: true/false`. Tool args, the human decision, and the tool result are three separate records. | MCP elicitation inside AG-UI is still an open issue as of May 2026. |
| [Vercel AI SDK `toolApproval`](https://ai-sdk.dev/docs/agents/tool-approvals) | A tool returns `user-approval`, `approved`, or `denied` before `execute`. Allowlist = `approved`. Unknown tool = `user-approval`. | Only helps if the loop is the AI SDK. Pi, goose and Claude Code will not honour it. |
| [LangGraph `interrupt`](https://docs.langchain.com/langsmith/server-mcp-elicitation) | Pause, persist, resume with the answer. Their Agent Server can turn that into MCP elicitation (protocol revision `2026-07-28`). | A graph framework is a second product. |
| [A2A](https://a2a-protocol.org/latest/specification/) `TASK_STATE_AUTH_REQUIRED` | v1.0 shipped 12 Mar 2026. A task can wait on a human, and the client may refuse. | Agent-to-agent discovery is out of scope for a 2-minute demo. |
| Claude Code / Codex hooks | `PreToolUse` can block (exit 2). The same stdin JSON shape is what [agent-replay](https://github.com/clay-good/agent-replay) and Langfuse already parse. OpenTelemetry's GenAI hook conventions are still an [open issue](https://github.com/open-telemetry/semantic-conventions-genai/issues/320) (Sep 2026). | Hooks watch someone else's harness. Useful in week two. Today we own the loop, so we emit the events ourselves. |
| MCP elicitation | The server asks the user a question mid-tool-call. | Needs a client that implements it. T3 might; a from-scratch page will not, in time. |

Smallest event that is still honest: append one JSON line per step to `events.jsonl` in the project folder (`agent`, `tool`, `args`, `status: proposed|allowed|denied|done`, `by`). The board is a view of those lines plus the markdown cards. Langfuse can subscribe later; the file is the demo.

## Scaleway, and which harness actually speaks it

Checked against [the pricing page](https://www.scaleway.com/en/pricing/model-as-a-service/) and the [supported-models doc](https://github.com/scaleway/docs-content/blob/main/pages/generative-apis/model-capabilities/supported-models.mdx) (that file's own validation date is 14 Aug 2026; the pricing table is the newer list and includes the same ids). [Function-calling doc](https://www.scaleway.com/en/docs/generative-apis/model-capabilities/use-function-calling/): every hosted chat model supports function calling. [OpenAI compatibility](https://www.scaleway.com/en/developers/api/generative-apis): `/v1/chat/completions` and `/v1/responses`, but only `function` tools, and several OpenAI parameters are ignored. First 1,000,000 tokens free, then the prices below, before tax, per million tokens, input / output.

| Model id | In / out | Tool calling on chat completions | Note for a demo |
| --- | --- | --- | --- |
| `gemma-4-26b-a4b-it` | €0.25 / €0.50 | Yes, including parallel. Vision. Apache-2.0. 256k. | Cheapest agent we have already seen work. Pi read and listed files with it on 6 Dec. |
| `qwen3.6-35b-a3b` | €0.25 / €1.50 | Yes. Vision. | Stronger agent numbers in our earlier notes, still cheap. |
| `qwen3.8-27b` | €0.60 / €3.30 | Yes. Reasoning efforts include `none`. | Better tool-use scores, easy to overspend if the loop retries. |
| `deepseek-v4-flash-0731` | €0.40 / €0.80 | Yes. Text and code, no vision on this row. | Good middle if Gemma rambles. |
| `deepseek-v4.1-flash-1017` | €0.60 / €1.80 | Yes. Vision. | Pricier. Skip unless Gemma fails the script. |
| `glm-5.3` | €1.80 / €5.50 | Yes. | Best open-weight agent scores in our earlier notes. Too expensive to debug against. |
| `gpt-oss-120b` | €0.15 / €0.60 | **Not on chat completions.** Scaleway says tool calling for this model is Responses API only. | Pi's Scaleway profile uses chat completions. Do not pick this id. |
| `qwen3-235b-a22b-instruct-2507` | €0.75 / €2.25 | Listed as chat, not code. | No. |

Our `.env.example` has `XAI_API_KEY` and no Scaleway key. On-site credits are for Grok. The demo model should be Grok through the OpenAI-compatible API, with the base URL and model id in one config object so a Scaleway key swaps in without a rewrite. Say that in the pitch: same loop, EU open-weight when the client requires it. Do not block the happy path on a key we do not have in the repo.

| Harness | Custom OpenAI base URL | Scaleway, specifically | Use today? |
| --- | --- | --- | --- |
| pi | Yes. `models.json` with `baseUrl`, `api: openai-completions`. | Yes, smoke-tested 6 Dec on Gemma, including tools. Local `npm install` in a prefix, no global install. | Best harness if we want a real CLI and a transcript. It has **no** permission prompts by design, so the approval gate has to be ours, outside pi, or pi will just act. |
| OpenCode | Yes. `package: @opencode/ai/providers/openai-compatible` and `settings.baseURL`. | Documented for any compatible server. **Not smoke-tested by us on Scaleway.** | Copilot-for-Obsidian already shells out to it. Fine later. |
| goose | Yes. `OPENAI_HOST` or a JSON file under `custom_providers` with `engine: openai`. | Same. **Not smoke-tested by us.** | Desktop app is slow to show. |
| Hermes | Yes. `provider: custom`, `base_url`. Needs a context window of at least 64k, which these models have. | Used in an earlier side project; **not retested today.** | Gateway, cron and kanban are real, and also a lot to configure in an afternoon. |
| Codex CLI | Responses API only. | 6 Dec: Gemma `/v1/responses` returned 422 `route_not_supported`. Scaleway's Responses docs have grown since. **Recheck before trusting.** | Poor fit. |
| Claude Code | Anthropic Messages only. | 6 Dec: `/v1/messages` on Scaleway returned 404. | Use it as a Grok Build / Claude worker, not as the EU model path. |

## Three projects we can still finish

Ranked. All three keep the agent visible and stop it before a side effect. Only the first one is aimed at Imploa's client, not at another engineer.

### 1. Needs you — a client project room (build this)

A local web page, two roles, one folder of markdown. The agency and the client both have the room open. The agent works in the open. It cannot send, publish, or close a card.

Architecture:

- Front end: one small web app, two browser profiles (Agency, Client). Columns: Backlog, Doing, Needs you, Done. Each card shows the agent's last action in a sentence, then the raw tool line underneath, collapsed.
- Files are the database: `project.md` (goal, allowlist), `cards/*.md` (frontmatter `status`, `owner`, `accepted-by`), `events.jsonl`. Obsidian can open the same folder. The demo does not require it.
- Model: Grok via `https://api.x.ai/v1`. Config switch to `https://api.scaleway.ai/v1` and `gemma-4-26b-a4b-it` if a key appears. One tool loop we write (OpenAI SDK or the AI SDK). Tools: `read_note`, `write_draft`, `propose_card`, `ask_human`.
- Approval: the allowlist in `project.md` auto-allows `read_note` and `write_draft` inside the project folder. `ask_human` always pauses. Anything else (send, delete, shell, a path outside the folder) writes a Needs-you card and does not run. Only a human click may set `accepted-by`. The agent tool schema has no field for that.
- Optional: one Langfuse trace per card, behind an env flag, so the sponsor logo is real.

Two-minute demo:

1. Open the room. The brief is already a card: "Café Wien wants a one-page site, German, no online booking yet."
2. Agency presses Start. The transcript shows the model reading the brief and writing `site/index.md`. The client window updates without a refresh trick (poll the file every second).
3. The agent proposes "ready for the client" and stops. It does not move the card to Done.
4. The client reads the page preview and the sentence of what changed, and presses Accept. The card closes with their name.
5. A second step tries to email the café. The allowlist does not include send. The card lands on Needs you with the exact draft. The client presses Refuse. The event log shows `denied` and who denied it.

Reuse: the allowlist and "propose, don't close"; AI SDK approval statuses or a 40-line version of the same; the AG-UI idea that the decision and the result are different records. Grok Build is how the app gets written, which is the 15% score, and Grok is the model in the demo.

Risks: a second autonomous agent will not fit. Script the email attempt as the same agent's next tool call. If Grok tool-calling flakes, pin one scripted fallback turn so the refuse beat still happens. Do not start with Obsidian, Docker, or pi-in-RPC. Add pi only if the first loop is done and boring.

### 2. The run wall — an engineer board on pi

Same files, but the UI is a T3-style transcript: every tool call, a diff, Allow and Deny. pi runs in RPC mode (already proven against Scaleway Gemma) and our page is the only permission layer, because pi will not ask.

Architecture: local `npm` install of `@earendil-works/pi-coding-agent` in the repo, `PI_OFFLINE=1`, model from env. The page tails pi's JSON-RPC. Deny means we do not return the tool result. Front end is the run wall, not a client role.

Demo: two cards, one agent. Allow a file edit, deny a shell command, show the denied call still on the card.

Reuse: pi, the 6 Dec `models.json` shape, crystl's approval card layout.

Risks: this is a worse T3. Judges who have just used T3, Agor or Multica will recognise it. pi can also act before our wrapper sees the call if we give it its built-in bash. Only build this if concept 1's loop is finished and we want a second screen for the engineer in the room.

### 3. The vault is the room

Agents write kanban markdown and a JSON Canvas. Humans tick a checkbox in Obsidian. A tiny local server tails the vault so we can still show a browser if the app misbehaves.

Architecture: no plugin install. A folder that happens to be an Obsidian vault. Optional community plugins only on our laptop, never in the pitch path.

Demo: split screen, Obsidian board on the left, browser tail of `events.jsonl` on the right. Agent adds a card, human ticks "accepted", agent is allowed to continue.

Reuse: hermes-kanban's markdown shape (not the plugin), Local REST API only if we need MCP and Obsidian is already open.

Risks: the highest chance of a dead demo. Plugin trust prompts, safe mode, and a judge without Obsidian. JSON Canvas does not update live by itself. Ship concept 1's folder so this remains a backup view, not the product.

## Recommendation

Build **Needs you** (concept 1). It is the only one of the three that a café owner and an agency can share, which is the sentence Imploa published. The engineer tools in the table already exist and are better than anything we will fork by 17:00. What they do not have is a non-engineer seat, a per-project allowlist stored in a file the client can read, and a hard rule that the agent proposes and a named human accepts.

Use Grok as the model, keep Scaleway as a base-URL swap, and keep the transcript on screen the whole two minutes. Mention Langfuse only if the trace is actually live. Leave Obsidian as a folder someone can open, not as a dependency.

## Sources

- Imploa: https://imploa.ai/ · https://luma.com/spacexai-vienna · https://www.linkedin.com/posts/achilleas-summa-90b6242b5_imploa-ai-is-sponsoring-the-spacex-hackathon-activity-7536716360580771840-gURd · https://de.linkedin.com/posts/jannekdrexl_big-news-wir-sind-hauptsponsor-beim-spacexai-activity-7536716402548875264-ZHkh · https://de.linkedin.com/posts/imploa_imploa-ai-x-grok-build-hackathon-vienna-activity-7536716547122151424-yuGZ
- Products: https://multica.ai/docs · https://github.com/multica-ai/multica · https://github.com/preset-io/agor · https://agor.live/multiplayer · https://preset.io/blog/agor-cloud-open-beta/ · https://t3.codes/docs/permission-modes · https://github.com/pingdotgg/t3code · https://github.com/githubnext/ace · https://ace.githubnext.com/ · https://maggieappleton.com/zero-alignment · https://slack.com/blog/news/slack-code-channels-for-agents · https://www.augmentcode.com/blog/intent-a-workspace-for-agent-orchestration · https://coder.com/blog/shared-workspaces-ga-from-personal-sandboxes-to-secure-team-infrastructure · https://coder.com/docs/workspaces/shared-workspaces · https://coder.com/docs/coder-agents · https://github.com/OpenHands/OpenHands · https://github.com/BloopAI/vibe-kanban · https://gitta.io/guides/parallel-coding-agent-tools · https://github.com/imbue-ai/sculptor · https://github.com/smtg-ai/claude-squad · https://crystl.dev/blog/desktop-app-gui-multiple-claude-code-sessions/ · https://www.macsuite.app/alternatives/vibe-kanban-alternatives · https://langfuse.com/resources/engineering/coding-agent-tracing
- Obsidian: https://community.obsidian.md/plugins/copilot · https://agentpedia.codes/blog/obsidian-ai-plugins-mcp-claude-code-guide · https://ivgraph.com/journal/obsidian-claude/ · https://github.com/GumbyEnder/hermes-kanban · https://3sztof.github.io/posts/obsidian-smart-connections-mcp/
- Protocols: https://github.com/ag-ui-protocol/ag-ui/blob/main/docs/concepts/interrupts.mdx · https://github.com/ag-ui-protocol/ag-ui/issues/231 · https://ai-sdk.dev/docs/agents/tool-approvals · https://docs.langchain.com/langsmith/server-mcp-elicitation · https://a2a-protocol.org/latest/specification/ · https://github.com/open-telemetry/semantic-conventions-genai/issues/320 · https://github.com/clay-good/agent-replay
- Scaleway and harnesses: https://www.scaleway.com/en/pricing/model-as-a-service/ · https://www.scaleway.com/en/docs/generative-apis/model-capabilities/use-function-calling/ · https://www.scaleway.com/en/developers/api/generative-apis · https://opencode.ai/docs/providers/ · https://goose-docs.ai/docs/getting-started/providers/ · https://localai.io/docs/features/coding-agents/

## Not verified this session

- The on-site sentence "teams don't know what their agents are doing" as an Imploa publication. The Luma wording is verified. The 10 Dec posts still said the theme was coming.
- T3 Code's LICENCE file, Langfuse's exact licence, Conductor's "joining Meta," and whether OpenHands still defaults confirmation to off.
- A live call to Scaleway or to `GET /v1/models`. Prices and tool-calling flags are from their docs and pricing page as fetched today. The Gemma-via-pi result is from our own notes of 6 Dec, not a new run.
- Codex against current Scaleway `/v1/responses`. The 422 is from 6 Dec.
- Whether Copilot for Obsidian can point OpenCode at Scaleway without a patch. The plugin page confirms it can run OpenCode with your own provider key.
- Coder's OSS-versus-Premium line for Agents, beyond what the docs pages above say.
