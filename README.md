# [Working Title]

The framework has no name yet, so "[Working Title]" stands in until one is chosen.

anpit is a software company from Zagreb. We build software for small and medium businesses, and we have started bringing AI to them as well. For the Grok Build Hackathon Vienna on 18 December 2026 we are putting forward a framework proposal. It is a technical framework, but also a social and business one, and it starts from one question: who is responsible for work when humans use AI agents inside a company?

Our answer is to treat every person in the company as one human plus one bot, count them as a single entity, and keep the human accountable for whatever the bot does. All of these pairs work from the company's second brain. Work gets handed around the way it would in a chat app: the director pings an employee, the employee's bot puts the task on their to-do list and tells them, and later tells the director when it is done. Every session is logged. An audit, which can run later rather than live, looks through those logs for processes that keep breaking and tools that are missing. The audit turns what it finds into specs, and the specs land on a shared canvas where an outside software company picks them up and builds the tools.

The framework is meant to be plug and play. We write down the specs first and choose tools that fit them afterwards, so Grok Bots, a voice provider or a particular model are example choices for one instance and not part of the definition.

We present the proposal as an invitation. Imploa, one of the organisers, is an AI implementation partner for the DACH Mittelstand and works in a way close to where anpit is heading. We would like to implement this with them.

## The loop

![Loop diagram](images/loop-diagram.png)

A non tech company talks to its tools through voice and generative UI. What comes out of that side is specs. The software company takes the specs as input, builds tools, and sends the tools back to the non tech company, which uses them and produces the next round of specs.

## Where this sits in the market

![Market overview](images/market-overview.png)

The market overview puts companies on the same loop, grouped by the part they cover: voice and generative UI, specs and shared workspaces, coding agent orchestrators, AI implementation partners, output and internal tools, and the feedback loop. The editable source is [images/market-overview.excalidraw](images/market-overview.excalidraw).

## Documents

The framework is described in eleven documents under [`docs/`](docs/README.md):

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
