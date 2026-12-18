# How similar tools market themselves, and what to steal for our 2-minute video

Written 18 Dec 2026, about 17:00, for Lovro's `video/SCRIPT.md` (v3). This is short on purpose. Each takeaway names the shot it changes.

## What the comparable products do

| Product | Their one-line pitch | What sells it |
|---|---|---|
| **Devin** (Cognition) | "Introducing Devin, the world's first AI engineer" | The "hook, look, trust" recipe: a bold claim, then it goes straight to the agent doing real work (no setup), then credibility. Its most-shared clip showed it finishing a *real* Upwork job. It was later debunked for cherry-picking, so **judges distrust staged demos**. |
| **Cursor Projects** (Nov 2026) | "The first workspace where software teams work side by side with all of their agents." "Multi-agent systems have so far served one person." | It names the gap (agents serve one person) and then shows teammate agents talking to each other. Proof is **scenarios, not metrics**: an on-call handover where the coordinator "picked up right where things stood", and agents spotting overlapping work. |
| **Lindy** | "Hire Lindy, get it done." "The AI employee that plugs into your tools, learns how you work…" | It treats the agent as a **hire**: role cards, each with a "First job", and a trust ladder ("Asks first", then "Handles it end to end"). Mockups show money numbers ("$6,850 collected this week"). |
| **GitHub Copilot coding agent** | "Assign an issue to Copilot like a teammate" | The 👀 reaction on the issue, then a PR appears. The GitHub artefacts *are* the proof. |
| **Lovable / Replit** | "Build an app with no code, in minutes" | A timer: "came together in under 7 minutes". The person on screen is non-technical. |
| **T3 Code** | One app for all your coding agents (Claude, Codex, Cursor, Grok) | Open source. The whole product is "no terminal juggling". |

## Where we are different (say this out loud)
Everyone above sells **agents to developers**, or a single AI employee. **Nobody shows a non-tech company whose
agents notice their own repeated work and get a software company to turn it into a tool.** Cursor's line,
"multi-agent systems have so far served one person", is our opening too, but for an estate agency instead of engineers.

Suggested hook (shot 1–2 VO or title card):
> "Every AI agent today works for one person. We gave a whole office their own, and let them notice what they keep re-doing."

## Takeaways for the video (mapped to SCRIPT.md v3)
1. **Hook in the first 5 s (Devin).** Put the bold claim *before* the HF office shot, or as on-screen text over it.
   Keep it **true**: after Devin, an honest claim plus a real recording beats hype.
2. **Skip setup and go straight to work (Devin).** Shots 3–5 are right. Cut any login or loading frames.
3. **Agents talking to agents is the "wow" (Cursor).** Hold shot 3 on Ana's bot asking Marko's bot, and Marko's bot
   *withholding* the seller's lowest price. That is our "agent-to-agent with permissions" moment, so give it 2 extra seconds.
4. **Trust ladder (Lindy).** Shot 4 (Marko can't approve, Ana can) is exactly "Asks first". Name it in the VO:
   "the bot asks first, a human signs".
5. **GitHub artefacts are proof (Copilot).** In shot 5 and after, show the **real issue #3 and the real PR** on github.com.
   Judges trust GitHub UI more than our UI.
6. **A timer or number (Lovable, Lindy).** Add one honest number on screen: "audit → spec → merged tool: N min"
   (from the take you record) or "3 one-off scripts → 1 shared tool".
7. **End on the gap, not the features (Cursor).** End card: "Agents that work for a whole company, not one person.
   Built with Grok Build." Add the repo URL and "all names are fictional".
8. **Grok Build visibility (15 %).** One 2–3 s caption: "every bot is a Grok Build (grok-4.7) thread; Grok Build also wrote the tool".

## Sources
- Devin recipe: https://sallysliu.substack.com/p/devins-viral-recipe ; debunk context: https://leaddev.com/process/what-devin-and-can-it-really-replace-developers
- Cursor Projects multiplayer: https://cursor.com/blog/projects-multiplayer
- Lindy: https://lindy.ai
- Copilot coding agent: https://github.blog/ai-and-ml/github-copilot/assigning-and-completing-issues-with-coding-agent-in-github-copilot/
- Lovable: https://lovable.dev/video/build-an-ai-app-with-an-ai-agent-lovable-for-the-complete-beginner
- T3 Code: https://moge.ai/product/t3-code
