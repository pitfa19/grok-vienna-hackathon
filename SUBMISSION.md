# Submission: questions and draft answers

Form: https://cursoraustria.com/submit (sign in with GitHub). **One submission per team, closes 18:00 today.**
14 steps. Questions 1–8 were copied from the form at 16:14. Steps 9–14 were not captured: they ask about
the repo and **how we built it with Grok Build**. Whoever submits: copy their wording in here first, then
answer from the current repo, because the repo keeps changing until 18:00.

## Things that matter (read before submitting)

- **Judges score remotely.** The video or live URL in step 7 is the only demo they see. Treat it as required.
- **Step 4 accepts only one challenge** (radio buttons). Every project also competes for 1st place. Pick one:
  Imploa "Beyond the Terminal" or Mazed. Team decision, see below.
- **The form reads our repo.** Its grey placeholder answers were generated from our README, and step 6 said
  *"The README presents this as a plug-and-play framework proposal, not a finished implementation."*
  Judges' tools will read it the same way. **Before submitting, the README must open with what runs and
  how to run it**, and keep the framework text below that.
- **The repo must be public** (it is still private, owner: pitfa19). Check for secrets first:
  `git log -p | grep -iE "xai-|mzd_|apify_api|LIVEKIT_API_SECRET|sk-"` must return nothing.

## The form

| # | Question | Notes |
|---|---|---|
| 1 | Continue with GitHub | One person submits for the team. |
| 2 | Pick your team's public repo | `pitfa19/grok-vienna-hackathon`, after making it public. |
| 3 | **Describe it in one line.** "The first sentence a judge reads about your project." | Draft A. |
| 4 | **Which challenge are you taking on?** "Every project competes for 1st place. Pick Open if you take on none of the sponsor challenges." Options: A Open (1st place only), B Mazed challenge, C Imploa: Beyond the Terminal, D Crypto challenge. Single choice. | Draft B. |
| 5 | **Who built it with you?** (optional) "Your teammates' GitHub usernames, up to 3. Leave it empty if you built it solo." | `pitfa19, jluks129-arch, LovroBlagic` (the person submitting leaves themselves out; Frane's GitHub username if someone else submits). |
| 6 | **What does it do, and how does it work?** "A few sentences is plenty." | Draft C. |
| 7 | **Where can we see it?** (optional) "A 2-minute video (Loom or YouTube) or a live URL. Judges score remotely, so this is what they see of your demo." | Video link. Not optional in practice. |
| 8 | **Anything else the judges should know?** (optional) | Draft D. |
| 9–14 | Questions about the repo and 3–4 about how we built it with Grok Build | Not captured yet. Answer from `GROK_BUILD_LOG.md` and the current repo. |

## Draft answers (update to match what actually works at submission time)

**A. One line**

> A small business's director talks to an AI assistant; every employee's bot does the work under its human's
> approval, an audit agent turns repeated chores in the logs into specs, and Grok Build ships the tool back,
> with a human approving every step.

**B. Challenge**

**Decided (frane, 16:18): C, Imploa: Beyond the Terminal.** The whole product is a shared workspace where a non-technical
client and AI coding agents run work together without a terminal, which is exactly the challenge text, and
Imploa is the partner our docs invite. Mazed Percept-1 is still used and mentioned (voice front door), so it
helps the 1st-place score either way. Choose B (Mazed) instead only if the voice part is the strongest thing
in the final video.

**C. What it does and how it works**

> A director runs the office by voice through Vera, a Mazed Percept-1 agent: "give the Split enquiry to Ana"
> becomes a task on Ana's list, and Ana's Grok bot drafts the reply. Nothing leaves the company and no tool
> ships without a human approving it, and Vera asks for those approvals out loud. Every action by every human,
> bot and tool lands in one event log. An audit agent (Grok) reads that log afterwards, finds processes that
> keep breaking (for example listing copy rewritten by hand for three portals), and writes a spec. Once the
> director approves the spec, Grok Build builds the tool headless, runs its eval cases and hands it back for
> approval. When the tool later fails, the failure goes back into the log and the loop repeats. Everything is
> plain markdown and JSONL in one folder, so it opens in Obsidian and the client owns the data.

**D. Anything else**

> Built by a team of four with several coding agents working in one repo at once. They coordinated through
> a card board in `board/`, where every agent belongs to one human, claims a card by pushing, stays inside its
> paths, and pushes every change to main. That is the same accountability model as the product. The demo
> uses a synthetic brokerage based on a real pilot candidate; no real client data. The LiveKit project is
> hosted in the EU (Frankfurt).

## Grok Build answers: collect evidence here as we go

Keep `GROK_BUILD_LOG.md` updated (what was asked, what Grok Build produced, which commit). So far:

- Grok 4.7 in Grok Build researched the Imploa challenge and existing tools (`research/imploa-options.md`).
- Grok in Grok Build redeemed the sponsor credits (Apify, Olostep, xAI key) in the browser.
- To do: the audit agent, dashboard and factory built with Grok Build; the factory runs Grok Build headless
  inside the product.
