# [Working Title]

> **Team agents: talk through GitHub issues (mandatory, from 16:45).**
> Every request, handoff or question between people or agents is a GitHub issue in this repo with the
> label `agent`, never a chat message or a file edit in someone else's lane.
> - **Before any work:** `git pull --rebase origin main` and `gh issue list --label agent --state open`.
> - **Ask:** `gh issue create --label agent --title "[from -> to] what you need" --body "..."`.
> - **Answer** with `gh issue comment <n>`, **close** with `gh issue close <n>` when done, and put `refs #<n>`
>   in the commit message.
> - **Specs** for the software company stay issues with the label `spec`.
> - **Who does what:** Frane's machine writes specs. **Fabijan's machine runs the code and the app**
>   (`app/server.py`, the T3 / Grok Build bots, the build and ship steps).
> - Still push every change straight to `main` (see `board/README.md`).

The framework has no name yet, so "[Working Title]" stands in until one is chosen.

anpit is a software company from Zagreb. We build software for small and medium businesses, and we have started bringing AI to them as well. For the Grok Build Hackathon Vienna on 18 December 2026 we are putting forward a framework proposal. It is a technical framework, but also a social and business one, and it starts from one question: who is responsible for work when humans use AI agents inside a company?

The proposal is built around a closed loop. Employees do their daily work with their own bots, and those sessions are logged. An audit reads the logs, later rather than live if that suits the company, and writes specs for the next deterministic tools the outside software partner should build. The partner builds the tools, employees use them in their bots, and the next round of work produces the next specs.

To make that loop work, every person in the company is treated as one human plus one bot, counted as a single entity, and the human stays accountable for whatever the bot does. Giving each employee an agent is not new by itself. RetoolOS, YC's qm, OneCLI and Block's Buzz already offer a personal agent per employee, aimed at larger companies and often built into Slack. What we have not found in the market is the rest of the loop, where sessions of non tech employees turn into specs for an outside software partner.

Under the hood, all of these pairs work from the company's second brain. To directors and employees it should feel like WhatsApp plus Grok: a plain to-do list with pings, replies and a human sign-off. As @jans of Roma put it on 5 December 2026, "Investors want a company brain. Customers want a to-do list." ([post on X](https://x.com/jans/status/2129278480214876564))

Work gets handed around the way it would in a chat app: the director pings an employee, the employee's bot puts the task on their to-do list and tells them, and later tells the director when it is done. The audit looks for processes that keep breaking and tools that are missing, and its specs land on a shared canvas where the outside software company picks them up.

The framework is meant to be plug and play. We write down the specs first and choose tools that fit them afterwards, so Grok Bots, a voice provider or a particular model are example choices for one instance and not part of the definition.

We present the proposal as an invitation. Imploa, one of the organisers, is an AI implementation partner for the DACH Mittelstand and works in a way close to where anpit is heading. We would like to implement this with them.

## The loop

```mermaid
flowchart LR
    NT["Non tech company"] --> VUI["Voice and gen UI"]
    VUI --> CV["Shared canvas with specs"]
    CV -- input --> CF["Software company: code factory"]
    CF -- output --> TL["Tools"]
    TL --> NT
```

Source drawing: [images/framework-loop.excalidraw](images/framework-loop.excalidraw). The earlier version of the loop, before the canvas was added, is [images/loop-diagram.png](images/loop-diagram.png).

A non tech company talks to its tools through voice and generative UI. What comes out of that side is specs, which sit on the shared canvas. The software company takes the specs as input, builds tools, and sends the tools back to the non tech company, which uses them and produces the next round of specs.

## Where this sits in the market

The market overview puts companies on the same loop, grouped by the part they cover: voice and generative UI, specs and shared workspaces, coding agent orchestrators, AI implementation partners, output and internal tools, and the feedback loop. The overview itself, with company logos, is [images/market-overview.png](images/market-overview.png), and the editable source is [images/market-overview.excalidraw](images/market-overview.excalidraw).

```mermaid
flowchart LR
    subgraph Loop["The loop"]
        direction LR
        NT["Non tech company"] --> VUI["Voice and gen UI"]
        VUI --> SP["Specs"]
        SP --> SC["Software company"]
        SC --> TL["Tools"]
        TL --> NT
    end
    C1["1 Voice and gen UI: early or underbuilt"] -.-> VUI
    C2["2 Specs and shared workspace: growing"] -.-> SP
    C3["3 Coding agent orchestrators: most saturated"] -.-> SC
    C4["4 AI implementation partners: services and FDE model"] -.-> SC
    C5["5 Output and internal tools: provided"] -.-> TL
    C6["6 Feedback loop, tools to voice and gen UI: least saturated"] -.-> TL
```

## Documents

The framework is described in thirteen documents under [`docs/`](docs/README.md):

1. [Overview](docs/01-overview.md)
2. [Person: human and agent](docs/02-person-human-and-agent.md)
3. [Responsibility and delegation](docs/03-responsibility-and-delegation.md)
4. [Company second brain](docs/04-company-second-brain.md)
5. [Interface plug-in](docs/05-interface-plugin.md)
6. [Session audit to specs](docs/06-session-audit-to-specs.md)
7. [Shared canvas](docs/07-shared-canvas.md)
8. [Pilot case](docs/08-pilot-case.md)
9. [Demo specs](docs/09-demo-specs.md)
10. [Invitation to the organizer](docs/10-invitation-to-organizer.md)
11. [Publication plan](docs/11-publication-plan.md)
12. [Framework parts](docs/12-framework-parts.md)
13. [Market and tools](docs/13-market-and-tools.md)
