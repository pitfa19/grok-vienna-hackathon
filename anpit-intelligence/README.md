# anpit intelligence

A fork of [T3 Code](https://github.com/pingdotgg/t3code) (MIT, upstream commit `68aea6d43fe8d6278717e41b2b9117c5c5ea8263`) for people who are not developers.
One instance is one person's bot: one chat, no sessions, it never ends. Instances message each other through
T3's own thread messaging, so a director's bot can hand work to an employee's bot and hear back when it is done.

T3 Code is the agent backend, so the engine behind every bot is a setting: Claude, Grok Build, Codex, Gemini,
or Pi for local models. Instances can run on different machines and reach each other over ssh or a private network.

## What we changed

| Where | Change |
|---|---|
| `apps/web/src/anpit/AnpitRail.tsx` | the left panel (environments, bots, connected devices), the admin's specs canvas, the to-do panel and the voice button |
| `apps/web/src/anpit/taskCard.tsx` | messages from other bots drawn as Task, Question, Answer and Done cards |
| `anpit/api.py` | side service for the panel: team and devices, specs, to-do lists, the audit button and the voice page |
| `../voice/anpit_voice.py` | the Percept-1 voice agent: what you say goes to your own bot |
| `apps/web/src/anpit/anpit.css` | hides terminal, diffs, git, thread details and the model picker. Hide only, nothing removed |
| `apps/web/src/components/AppSidebarLayout.tsx` | renders the rail in place of the thread list |
| `apps/web/src/routes/_chat.index.tsx` | opens the instance's single chat on start |
| `apps/web/src/branding.ts`, `apps/web/vite.config.ts`, `apps/web/index.html`, `apps/web/public/` | name and logo |
| `anpit/setup.sh` | creates three instances (Ivan the director, Ana and Marko), their working folders and their bots |
| `anpit/ping` | bot to bot messaging: task, question, answer, done |
| `anpit/audit` | lets the admin bot read the other bots' conversations to find missing tools |
| `anpit/rules.md`, `anpit/admin.md` | the rules every bot starts with |

Everything else is upstream T3 Code, unchanged. See `LICENSE` and `third-party-licenses/`.

## Left out of this copy

To keep the repository small we did not copy upstream's mobile, desktop, marketing and docs apps, its brand
assets, evals, infra and native helpers. The web app and the server are complete. We built and ran this tree on
macOS with those folders still present on disk, so a fresh clone may need
`pnpm install --no-frozen-lockfile`. That path is not tested.

## Run

Needs Node 26, pnpm 12 and one signed-in agent CLI (we used Claude Code).

```sh
cd anpit-intelligence
pnpm install
pnpm exec vp run --filter @t3tools/web build && pnpm exec vp run --filter t3 build
T3BIN="node $PWD/apps/server/dist/bin.mjs" ./anpit/setup.sh     # three instances on ports 4101 to 4103
node apps/server/dist/bin.mjs pair --base-dir ~/.anpit/ivan       # prints a sign-in link for Ivan's instance
```

For the left panel, the to-do panel, the specs canvas and voice, also start the side service and the voice agent.
Both read the Mazed and LiveKit keys from `.env` in the repository root (see `.env.example`):

```sh
cd ../voice
uv run --with fastapi --with uvicorn ../anpit-intelligence/anpit/api.py &    # port 4100
uv run anpit_voice.py dev &
```

The side service has no login of its own. Keep it on a private network.

Then, in Ivan's window: "Give the Novak enquiry to Ana." A task arrives in Ana's chat. Her bot may ask Marko's bot
a question on the way. When Ana answers, Ivan's bot reports it.

T3 Code is a trademark of its owners (see `TRADEMARK.md`). This fork does not use the T3 name or logo as its own.
