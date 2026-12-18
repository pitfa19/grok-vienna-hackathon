# anpit intelligence

Every person in a company gets one bot. The bots hand work to each other, and the daily work turns into specs for new tools.

Built by anpit, a software company from Zagreb, at the Grok Build Hackathon Vienna, 18 December 2026.

## What runs today

Four people, four bots, each in its own instance of the app, messaging each other through T3 Code's own thread messaging.

- **Delegate:** the director types or says "Delegate this to @ana". A task card arrives in Ana's chat and on her to-do panel.
- **Bots ask each other:** Ana's bot asks Marko's bot one question about his listing. Marko's bot answers from his private notes and leaves out what is confidential.
- **Report back:** Ana answers in her own words, and the director's bot reports it.
- **Audit and specs:** the admin's bot reads the other chats and writes specs for missing tools. Only the admin sees the specs canvas.
- **Generated UI:** "Show me last week's sales as a chart" draws a chart and a table in the chat.
- **Voice:** "Talk to your bot" opens a Mazed Percept-1 call that passes what you say to your own bot.
- **Environments:** the left panel shows your device and its route, the machine running the bots, and every connected device.

Watch it: [`video/anpit-intelligence-new-panel.mp4`](video/anpit-intelligence-new-panel.mp4) (65 s, silent screen recording). More clips and the story step by step are in [`DEMO.md`](DEMO.md).

Run it: see [`anpit-intelligence/README.md`](anpit-intelligence/README.md). It ran on one Mac mini today. A fresh clone has not been tested.

Not built: turning a spec into a shipped tool, and approvals as a separate step. Voice joins the call, but a full spoken exchange has not been tested.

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

## Where this sits in the market

![Market overview on the loop](images/market-overview.png)

Companies placed on the same loop, grouped by the part they cover. The least crowded part is the feedback loop from tools back to daily work, which is where this project sits. More in [Market and invitation](docs/03-market-and-invitation.md). Editable source: [`images/market-overview.excalidraw`](images/market-overview.excalidraw).

## What is in this repo

| Path | What it is |
|---|---|
| [`anpit-intelligence/`](anpit-intelligence/) | The app: a fork of [T3 Code](https://github.com/pingdotgg/t3code) (MIT) with the coding UI hidden. One instance is one person's bot |
| [`docs/`](docs/README.md) | Three short documents: the framework, the demo, the market and our invitation to Imploa |
| [`seed/`](seed/) | Synthetic brokerage data: a listing feed, two buyer enquiries, private notes, last week's sales |
| [`voice/`](voice/) | Voice agent on Mazed Percept-1. `anpit_voice.py` is the one the app uses |

[`video/`](video/) and [`research/`](research/) hold the video script and background notes. The first prototype and the team's first plan were removed on 18 December and are in the git history.

## Tools

- **Agent engine:** a setting in T3 Code. Today's instances run Claude. The first prototype ran every bot as a Grok Build session, see [`GROK_BUILD_LOG.md`](GROK_BUILD_LOG.md). Other engines T3 Code supports have not been run in this fork.
- **Voice:** Mazed Percept-1 over LiveKit, started from the app.
- **Data:** synthetic only. No real client data and no real buyer names.

## Documents

1. [The framework](docs/01-framework.md)
2. [The demo](docs/02-demo.md)
3. [Market and invitation](docs/03-market-and-invitation.md)
