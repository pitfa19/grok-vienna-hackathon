# 13 Market and tools

This document lists the companies, tools and papers we found while researching [Working Title], grouped by the part of the loop they cover. It says what each one is good for and which ones we would not build on. Most links were checked on 18 December 2026, and a few come from our own notes where the site turns away automated checks (Reddit, Scaleway). A name with no link is one we saw on the market overview drawing or in earlier discussion but did not check against its own page, so treat it as a name to look up, not a verified claim.

The research behind it is in our vault notes: the market overview drawing [images/market-overview.excalidraw](../images/market-overview.excalidraw), the prior art notes and the implementation options in [research/imploa-options.md](../research/imploa-options.md). The working list of tools per framework part is [12 Framework parts](12-framework-parts.md).

## Market map overview

The market overview drawing puts companies on the same loop as our framework and groups them into six clusters.

| # | Cluster | State on the drawing | Companies and tools on the drawing |
|---|---|---|---|
| 1 | Voice and gen UI | Early or underbuilt | Mazed, ElevenLabs, CopilotKit / AG-UI, EpicPRD, WorkPM, Kalyro |
| 2 | Specs and shared workspace | Growing | Linear, AWS Kiro, Obsidian, Notion |
| 3 | Coding agent orchestrators | Most saturated | Cursor, Devin (Cognition), Claude Code, OpenAI Codex, Factory, Conductor, HumanLayer, T3 Code |
| 4 | AI implementation partners | Services and FDE model | Imploa, Palantir, anpit |
| 5 | Output and internal tools | Crowded | Retool, Lovable, n8n, v0 |
| 6 | Feedback loop, tools back to voice and gen UI | Least saturated | Closed loop from live worker exceptions through voice and gen UI to a spec change, eval and agent fix. Today this is mostly human FDEs (Palantir, MSPilot, Simple AI), with almost no automated product |

The prior art research looked at the same space through the four pillars of the framework. The two views agree on where the opening is.

### Personal agents per employee and company second brains (crowded)

- [RetoolOS beta](https://retool.com/blog/introducing-retoolos) (15 December 2026): "a personal agent for every employee", inside Slack, running in the company's cloud, with memory and skills in files with permissions. It also says a team can turn a predictable step into code so it does not cost a model call every time. Aimed at enterprises.
- [YC qm](https://github.com/yc-software/qm/) (MIT, about 16,700 stars): "a multiplayer agent harness for teams in Slack and on the web", with an isolated scope per person, channel and shared chat ([HN, 31 July 2026](https://news.ycombinator.com/item?id=49126604)).
- [OneCLI](https://news.ycombinator.com/item?id=49363710) (YC S26, Launch HN 19 August 2026): "giving every employee a secured, sandboxed personal agent", with human approval in chat and team policy.
- [Block Buzz](https://block.xyz/inside/introducing-buzz-where-humans-and-agents-work-together) (21 July 2026, [repo](https://github.com/block/buzz), Apache-2.0): an open source workspace on Nostr where humans and agents share rooms, and agents have their own identities and permissions.
- Company brains: [Almanac](https://news.ycombinator.com/item?id=49511007) (YC S26) and [Hyper](https://news.ycombinator.com/item?id=48387095) (YC P26).
- [Dolly](https://www.reddit.com/r/LangChain/comments/1t690ys/built_dolly_a_peremployee_llm_agent_that_handles/) (Reddit, May 2026, seen only in search snippets): a per-employee agent that answers workplace messages on the employee's behalf. That is the opposite of our rule that the human stays accountable and is the only one who talks to their own bot.
- On X, [@harryhsu88](https://x.com/harryhsu88/status/2122978481336377647) (18 November 2026) made the accountability point we rely on: "One agent per employee ... you always know who owns what it did."

Because this part is crowded, we do not lead with "one agent per employee". We lead with the loop, where daily work in employees' bots produces specs for the next tools.

### Delegation between agents and accountability (partly covered)

- [Oathe](https://oathe.ai/coordination/): passes work from your assistant to a coworker's assistant. The coworker accepts or rejects, another agent checks the result, and the task keeps a record of who owns it and what done means. Aimed at coding agents and always-on assistants.
- [P2a](https://p2a.sh/): a messaging network where agents have addresses like `code@sam`, so your assistant can settle a meeting time with a colleague's agent. Private beta.
- Dispatch (Reddit r/ClaudeAI, August 2026, snippets only): sends plain-English tasks to another person's agent. [Thread](https://www.reddit.com/r/ClaudeAI/comments/1vtlhbl/built_a_way_to_send_tasks_to_other_peoples_ai/)
- Accountability debate: Box CEO Aaron Levie said on 9 December 2026 that AI "might change where in the hierarchy that accountability has to lie", and Atlassian's CEO said "People are responsible for the systems they build and the work they produce." ([Business Insider](https://www.businessinsider.com/box-ceo-adam-levie-ai-agents-change-accountability-workplace-2026-12))
- Paper: [Getting a Grip: Operating Human-Agent Software Teams Through Governed Messages](https://arxiv.org/abs/2611.00689) (Granitzer et al., Passau and IT:U Linz, 31 October 2026) proposes typed messages, rooms and an attributable append-only record for human-agent teams.
- Paper: [HAIF](https://arxiv.org/abs/2602.07641), a human-AI integration framework (Bara, 7 February 2026).

Most of these handoffs are built for developers. None of them we found ties the handoff to a non tech employee whose bot keeps their to-do list and reports back.

### Voice, generative UI and spec intake (early)

- [Mazed](https://www.mazed.ai/) builds voice and video call agents, with an agent canvas, connectors and deployment to phone, web or video. Their model Percept-1 is a conversational audio-vision model ([docs and playground](https://percept.mazed.ai)). It is the voice front door in today's instance of this repo (`voice/agent.py`). Mazed has no public API reference yet, so the safest route is the canvas, the web embed and MCP tool calls.
- ElevenLabs and CopilotKit / AG-UI appear on the drawing for voice and generated screens. [AG-UI interrupts](https://github.com/ag-ui-protocol/ag-ui/blob/main/docs/concepts/interrupts.mdx) let a run pause for a human decision and resume with approved or denied, and they keep the tool arguments, the human decision and the tool result as separate records. That fits our approval step, where the approval must clearly be the human's.
- A2UI and MCP Apps are other ways to return generated screens. We did not verify them for this document.
- Voice and PRD intake tools: EpicPRD, WorkPM and Kalyro are on the drawing. Spectra (SHAFF622/voice-prd), SpecTalk (llamojha/specVoice), PrintMoneyAI and TaskyTrack came up in our discussion.
- The "grill me" interview pattern, where an agent questions a person until an idea is pinned down, is a way to turn a spoken request into a spec.

### Coding orchestrators and agent harnesses (most saturated)

- [T3 Code](https://github.com/pingdotgg/t3code): an open source control plane for coding agents. It runs Claude Code, Codex, OpenCode, Grok Build, Antigravity, Kiro, Pi and any ACP agent. It has a [built-in Pi provider](https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-pi.md) and an [official MCP server for outside agents](https://github.com/pingdotgg/t3code/blob/main/docs/user/outside-agents.md) with tools to launch, wait for, read and list threads.
- [Pi harness](https://github.com/earendil-works/pi) (MIT): can run headless over [RPC](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/rpc.md) and talks to local or self hosted models (llama.cpp, Ollama, LM Studio, vLLM and other OpenAI-compatible endpoints) through [`models.json`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/models.md).
- Grok Build: the event's coding agent, with hackathon credits. [Grok Build Cloud Agents](https://docs.grok.com/build/agents-window/cloud-agent) are described as multiplayer by default, and teammates can steer one running agent from Slack, Teams, Linear, Jira or GitHub ([Linear integration](https://docs.grok.com/build/agents-window/integrations/linear)). A Linear issue handed to Build is a client flow that needs no terminal.
- [T3 Tots](https://github.com/Deepusleepy/t3-tots) (MIT): a Grok Bot companion that pairs T3's MCP server with helper scripts and skills for Grok Bot, Claude Code, Codex, Cursor and Hermes.
- [HumanLayer](https://github.com/humanlayer/humanlayer) (Apache-2.0): a multiplayer coding agent workspace for Claude Code, Codex, OpenCode and Pi, with orgs and invites. The closest open source match to a shared team workspace, but a heavy stack to self host in one day. [humanlayer-pi](https://github.com/humanlayer/humanlayer-pi) mirrors Pi sessions into it.
- [Mira](https://mira.pro/): a multiplayer agent workspace for Claude Code and Codex. [Conductor](https://www.conductor.build/docs/cloud/collaboration): shared cloud workspaces with presence and hand-off. [Zed Delta](https://zed.dev/blog/delta-public-beta): a multiplayer environment with shared threads.
- [Cyrus](https://github.com/cyrusagents/cyrus) (Apache-2.0): an issue assigned in Linear, Slack, GitHub or GitLab starts a background agent.
- [Clara](https://github.com/sherwinvishesh/clara) (Apache-2.0): the board is Markdown files in the repo, people use a CLI and web board, agents use MCP. A good model for a board that Obsidian can open.
- Cursor, Devin, Claude Code, OpenAI Codex and Factory are on the drawing as coding agents.
- Multica and Agor are shared boards over coding CLIs, but their licences carry extra terms ([research/imploa-options.md](../research/imploa-options.md)).

What to skip as a base:

- [Vibe Kanban](https://github.com/BloopAI/vibe-kanban): the README says it is sunsetting. Borrow the board-to-workspace idea only.
- [Paradev](https://github.com/ParadevAI/Paradev) and [Emdash](https://github.com/generalaction/emdash): parallel agent workspaces for one user, not multiplayer.
- [OpenHands](https://github.com/OpenHands/OpenHands): a large platform. Too big to take on as a base in one day, and we do not need to rebuild an orchestrator when T3 Code already runs the engines we use.

### Session audit, task mining and trace-to-tool work (crowded in enterprise and dev, open for non tech SMBs)

Screen and interview task miners, sold to enterprises:

- [Worktrace AI](https://www.worktrace.ai/platform): observes screens and maps processes, and says each opportunity becomes an agent specification.
- [Voxera](https://voxera.us/): AI interviews employees with screen sharing and produces an agent specification.
- [Infrastruct](https://www.infrastructs.com/): observer agents shadow employees and promise an automation roadmap in 14 days.
- [Neivan Observation Module](https://neivan.ai/assessment): spots repeating jobs and drafts automations.
- [Mimica](https://www.mimica.ai/product) (desktop capture), [Scribe Optimize](https://scribe.com/optimize) and [Sonsara discovery interviews](https://sonsara.ai/discovery).

These watch screens or interview people. Our audit reads the logged sessions of the employees' own bots, can run later if that suits the company, and reports on processes, never on individual people. That is the contrast to draw against task mining.

Trace-to-tool and workflow crystallization, mostly for developer agents:

- [Progressive Crystallization](https://arxiv.org/abs/2607.07052) (Arun Malik, Microsoft, July 2026): moves repeatedly validated agent behaviour into deterministic workflows. In a production system for cloud networking incidents the deterministic share rose to 45% over eight months, and agent cost per incident fell by more than 70%.
- [FlashScript](https://arxiv.org/abs/2610.33876) (USC and Microsoft, October 2026): compiles a successful agent run into a neuro-symbolic program, using about 70 times fewer input tokens than a skill guided agent.
- [TraceCompiler](https://arxiv.org/abs/2608.02680) (EPFL and Binome, August 2026): mines agent traces into mostly deterministic workflows.
- [Trace2Skill](https://arxiv.org/abs/2603.25158) (Alibaba Qwen team): distills trajectories into skills.
- [Harn workflow crystallization](https://harnlang.com/workflow-crystallization.html): mines repeated traces into a reviewable workflow skeleton, and leaves writing the step bodies to a human.
- [Hivemind](https://github.com/activeloopai/hivemind) (ActiveLoop): turns traces into reusable skills.
- [Zoku](https://github.com/kasparovabi/zoku): watches Claude Code sessions and finds repeated workflows.
- [vibe-spec](https://marmelab.com/blog/2025/10/30/vibe-spec-generate-specifications-from-coding-agent-logs.html) (Marmelab, October 2025): generates specifications from coding agent conversation logs.

These papers give the cost and reliability case for turning repeated ad hoc work into deterministic tools. They work on traces inside technical systems. We have not found one that applies the idea to non tech employees' bot sessions and hands the result to an outside software partner.

### AI implementation partners and shared client canvases (thin on tooling)

- [Imploa AI GmbH](https://imploa.ai/), Freiburg im Breisgau: an AI implementation partner for family businesses and the Mittelstand in DACH. It puts agents into phone, email, documents and back office, from workshop to pilot, rollout and ongoing operation, on its own GDPR compliant platform with EU hosting ([research/imploa-options.md](../research/imploa-options.md)). It is a sponsor of this hackathon and runs the "Beyond the Terminal" challenge ([Luma](https://luma.com/spacexai-vienna)). We present anpit as a Croatian company working in a similar way and invite Imploa to implement the framework with us.
- Palantir is on the drawing as the FDE model for large organisations.
- MSPilot and Simple AI are on the drawing as today's human FDE approach to the feedback loop.
- [Nexibeo](https://nexibeo.com/solutions/requirements-to-deployment-ai-delivery-workspace/): a requirements-to-deployment AI delivery workspace sold to agencies.
- [Nimbalyst](https://nimbalyst.com/consulting/): a shared workspace for consulting engagement teams and coding agents.

## Existing best tools and what each is for

The framework is plug and play, so these are choices for today's instance, not part of the definition.

| Tool or layer | Best for | Why pick it, or skip it |
|---|---|---|
| [T3 Code](https://github.com/pingdotgg/t3code) | Running and supervising coding agents on our machines, from desktop, web or phone | Our preferred base. It runs Grok Build and Pi, and outside agents such as Grok Bot can start and read threads through its MCP server. Guest links show only one thread to one guest, so a team or client board needs a thin layer on top. |
| [Pi harness](https://github.com/earendil-works/pi) | The bot or agent loop when the model must be local or self hosted in the EU | Points at any OpenAI-compatible endpoint through `models.json`. It runs inside T3 Code through the built-in Pi provider. |
| Grok Bots and Grok Build | The person bot and the tool builder in today's instance | Hackathon credits on site. Grok Build can be steered from Linear, which suits a no-terminal client flow. |
| [Mazed Percept-1](https://percept.mazed.ai) | The voice way in: delegating by voice and getting spoken replies | Already works in `voice/agent.py`. No public API docs yet, so stay with the LiveKit agent and MCP tool calls. |
| [AG-UI](https://github.com/ag-ui-protocol/ag-ui/blob/main/docs/concepts/interrupts.mdx), A2UI, MCP Apps | Generated screens for review and approval | AG-UI interrupts record the human decision separately from the result, which matches our approval rule. A2UI and MCP Apps are alternatives we have not checked. |
| Scaleway EU models, e.g. Gemma 4 26B | Private data and anything derived from it | EU hosted and cheap, and Pi already ran `gemma-4-26b-a4b-it` with tool calls in our December tests ([Scaleway pricing](https://www.scaleway.com/en/pricing/model-as-a-service/)). |
| Frontier cloud models, e.g. Grok or Claude | Harder tasks on data a human approved as public | Only for approved public data, following the data boundary in [04](04-company-second-brain.md). |
| Obsidian or a plain Markdown vault | The company second brain, specs and the session log | Plain files in git that people and bots can both read, with no vendor lock-in. Today's instance uses a Markdown folder. |
| [HumanLayer](https://github.com/humanlayer/humanlayer) | A reference for multiplayer team views | Borrow UI ideas. Too heavy to self host in one day. |
| [Clara](https://github.com/sherwinvishesh/clara) | A model for a Markdown board with agents | Borrow the file format. |
| [Vibe Kanban](https://github.com/BloopAI/vibe-kanban) | Board-to-workspace idea only | Skip as a base, it is sunsetting. |
| [Paradev](https://github.com/ParadevAI/Paradev), [Emdash](https://github.com/generalaction/emdash) | Parallel work for one developer | Skip for a multiplayer canvas. |
| [OpenHands](https://github.com/OpenHands/OpenHands) | A full development platform | Skip as a base. We do not need to rebuild an orchestrator. |
| Screen and interview task miners (Worktrace AI, Voxera, Infrastruct and others) | Enterprise process discovery | Not for us. They watch screens or interview staff, and our audit reads bot session logs instead. |

## Where the gap still sits

Each part of the loop has neighbours. Personal agents per employee are crowded, delegation between agents exists mostly for developers, voice and generated screens are early, and turning traces into tools is well studied for coding agents. What we did not find is all of it joined up for a non tech small business: employees work with their own bots and stay accountable, an async audit reads those bot sessions for broken processes and repeated manual steps, the findings become specs on a canvas that only admins and authorised employees can open, and an outside software partner builds the tools and maintains them. That closed loop is what we propose, and it is the part the market overview marks as least saturated.
