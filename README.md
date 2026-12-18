# anpit intelligence

Every person in a company gets one bot. The bots hand work to each other, and the daily work turns into specs for new tools.

Built by anpit, a software company from Zagreb, at the Grok Build Hackathon Vienna, 18 December 2026.

## The idea in five lines

1. **One human, one bot.** They count as one. The human answers for what the bot does.
2. **You talk only to your own bot,** by voice or text. Bots carry tasks and questions between people.
3. **Every chat is kept.** An audit reads the chats later and finds work people keep redoing by hand.
4. **Each finding becomes a spec** on the director's canvas. An outside software company builds the tool.
5. **The tool comes back to every bot,** and the next round of work produces the next specs.

## The use case

A director hands a buyer enquiry to an estate agent. Nobody opens a terminal, and nobody talks to another person's bot.

![Sequence: the director hands an enquiry to Ana](images/usecase-sequence.png)

## The loop

![Loop from daily work to new tools](images/tool-loop.png)

## What is in this repo

| Path | What it is |
|---|---|
| [`anpit-intelligence/`](anpit-intelligence/) | The app: a fork of [T3 Code](https://github.com/pingdotgg/t3code) (MIT) with the coding UI hidden. One instance is one person's bot |
| [`docs/`](docs/README.md) | Three short documents: the framework, the demo, the market and our invitation to Imploa |
| [`seed/`](seed/) | Synthetic brokerage data: a listing feed, two buyer enquiries, private notes |
| [`voice/`](voice/) | Voice agent on Mazed Percept-1 |

[`video/`](video/) and [`research/`](research/) hold the video script and background notes. The first prototype and the team's first plan were removed on 18 December and are in the git history.

## Tools

- **Agent engine:** a setting. Today's instance runs Claude through T3 Code. The first prototype ran every bot as a Grok Build session, see [`GROK_BUILD_LOG.md`](GROK_BUILD_LOG.md).
- **Voice:** Mazed Percept-1.
- **Data:** synthetic only. No real client data and no real buyer names.

## Documents

1. [The framework](docs/01-framework.md)
2. [The demo](docs/02-demo.md)
3. [Market and invitation](docs/03-market-and-invitation.md)
