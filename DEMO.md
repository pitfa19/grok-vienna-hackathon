# Demo: what runs today

State at 17:50 on 18 Dec 2026. One browser window per person. Each window is its own instance of
anpit intelligence (the T3 Code fork in `anpit-intelligence/`), all three running on Fabijan's Mac mini.
Sign-in links are not in this repo: ask Fabijan.

| Window | Person | What only this window has |
|---|---|---|
| 1 | Ivan, director and admin | the audit |
| 2 | Ana, estate agent | |
| 3 | Marko, estate agent | private notes on his listings |

The left rail in every window lists the team and the machine each bot runs on, read live from each instance.

## The story, as tested

1. **Ivan types:** "Give the Novak enquiry to Ana." His bot sends the task to Ana's bot (7 s).
2. **Ana's window:** the task arrives from Ivan. Her bot puts it on her to-do list, checks the listing feed
   (sold, no price, wrong city and over budget are excluded) and tells her what it found.
3. **On its own, Ana's bot asks Marko's bot** one question: does the garage belong to flat L104, and can the
   owner sell in January? No buyer details go along.
4. **Marko's window:** his bot answers from Marko's private notes and tells Marko it left out the price the
   owner mentioned in confidence.
5. **Ana types:** "Write the draft and tell Ivan." Her bot writes the draft and reports to Ivan's bot.
6. **Ivan's window:** his bot reports that Ana's draft is ready.
7. **Ivan types:** "Run an audit." His bot reads the other bots' chats and writes specs for missing tools
   into `specs/` (four in the test, 30 s). The findings are about the process, not about people.

Marko's window never shows the buyer's enquiry.

## Also in the app

- **Delegating with a mention:** "Delegate this to @ana" works the same way as naming her.
- **To-do panel:** on the right. A delegated task appears there with who sent it.
- **Task cards:** messages from other bots are drawn as Task, Question, Answer and Done cards.
- **Environments:** the left panel shows this device and its route, the machine with its bots, and every connected device.
- **Specs canvas:** only in the admin's window, with a Run audit button.
- **Generated UI:** "Show me last week's sales as a chart" draws a chart and a table in the chat.
- **Voice:** "Talk to your bot" opens a Mazed Percept-1 call. What you say goes to your own bot. The agent joins the call. A spoken exchange has not been tested end to end.

Clips of all of this are in `video/`. The newest is `anpit-intelligence-new-panel.mp4`.

## Not built

- Approvals as a separate step. The bot relays, the human answers and handles the work.
- Building a tool from a spec. The specs stop at the admin's canvas.

## Who does what

Fabijan is the only one writing code. Frane, Lovro and Josip work on the demo, the video and the submission.
The only fixed time is the organisers' deadline: submit before **18:00**.
