# Demo video script (≤ 2:00), v3

Submission: cursoraustria.com/submit, video ≤ 2 min, judged remotely, so this video is the demo.
Challenge: **Imploa "Beyond the Terminal"** (plus 1st place). Judging: agent capability 30 %, usefulness 25 %,
Grok Build 15 %, creativity 15 %, demo 15 %.

## What changed from v2 (repo state at 16:41)
- **It follows what actually runs: Fabijan's `app/`.** The director is Ivan, the estate agents are Ana and Marko,
  and the buyer enquiry is Petra Novak's: a 2-bed flat in Zadar, strictly €250k. Each person's bot is a
  Grok Build thread in T3 Code.
- **New repeated problem, found by the real audit:** for every enquiry, Ana's bot wrote a fresh one-off script
  to search the listings, and the second used a different budget rule than the first. The audit filed this as
  spec issue #3, "Shared listing matcher". The listing-copy story from v2 is gone.
- **Vera is gone.** Voice was dropped at 16:21 and the director types in the workspace instead. If Frane wires
  Percept-1 into `POST /api/chat` before recording, shot 3 can be spoken instead. Nothing else changes.
- **No terminal anywhere on screen.** The challenge is "without a terminal". Grok Build's work shows up as
  canvas messages and a GitHub pull request, never as a console.
- The voiceover keeps the v2 humanizer rules: spoken, concrete, no stock phrasing.

## Ground rules
- `HF` = Higgsfield-generated, only for people and places. `SCR` = real screen recording of the running app.
  Every product claim is an `SCR` shot. Never generate product UI.
- VO is a teammate's own voice, accent included. No AI voice.
- The brokerage, Ivan, Ana, Marko and Petra Novak are made up. The end card says so.
- **Numbers in the VO must match the run you record.** If the audit says "3 of 3" in your take, say three.

## Shot list

| # | Time | Src | Picture | Sound |
|---|---|---|---|---|
| 1 | 0:00–0:06 | HF | Ana at her desk in a small stone-walled office by the sea, winter morning light, reading an email on her laptop, chin on her hand. | **VO:** "Ana sells flats on the Croatian coast. This morning a couple wrote in: two bedrooms in Zadar, two hundred and fifty thousand euros, not a cent more." |
| 2 | 0:06–0:10 | HF | Ivan, the director, about 55, in the doorway of his glass-walled office with a coffee, glancing over at Ana's desk. | **VO:** "Ivan runs the office. He decides who takes which enquiry." |
| 3 | 0:10–0:30 | SCR | Workspace page as Ivan: he types "Give the Novak enquiry to Ana." A task lands on Ana's to-do list. Switch to Ana: her bot is working, and its feed shows it asking Marko's bot about the garage on L104. | **VO:** "In our workspace everyone has their own Grok bot. Ivan hands the enquiry to Ana, and her bot asks Marko's bot about the garage on one of his flats. Marko's bot answers that one question and keeps the seller's lowest price to itself." |
| 4 | 0:30–0:42 | SCR | Ana's draft reply in review. Switch to Marko: Approve is refused. Switch to Ana: she reads, clicks Approve. Ivan's view shows "done". | **VO:** "The draft waits for Ana. Marko can't approve it, only she can. Then Ivan's bot tells him it's done." |
| 5 | 0:42–1:00 | SCR | Shared canvas as Ivan: he clicks Run audit. A new spec appears, "Shared listing matcher for buyer enquiries". Zoom in on the evidence lines and on "estate-agent-a". | **VO:** "For every enquiry, Ana's bot wrote a brand-new script to search the listings, and the second one used a different budget rule from the first. The audit found that in the session logs and wrote a spec for a proper tool. It talks about roles, so the spec says estate agent A, not Ana." |
| 6 | 1:00–1:20 | SCR | Ivan approves the spec on the canvas. The canvas shows "Grok Build started on spec #3" (speed up, "4×" in the corner), then the pull request on GitHub: the new tool, its tests passing, "Built by Grok Build from the spec on the shared canvas". | **VO:** "Ivan approves it. Grok Build builds the tool on its own branch, tests it against the spec's examples and opens a pull request for the software company." |
| 7 | 1:20–1:35 | SCR | The PR is accepted and the tool lands in every bot's `tools/`. A second enquiry (Horvat) goes to Ana, and this time her bot's feed shows it calling `listing-match` instead of writing a script. | **VO:** "Once it ships, every bot has it. The next enquiry is one command, with the same budget rule for everyone." |
| 8 | 1:35–1:40 | HF | Ana leans back, picks up her coffee, looks out at the harbour. | Room tone only. |
| 9 | 1:40–1:48 | SCR | The person settings: each bot is a T3 Code thread, engine Grok Build by default, with Claude, Codex, Gemini and Pi also selectable. | **VO:** "Each bot is a T3 Code thread, so the engine is just a setting, and it can all run on the company's own machine." |
| 10 | 1:48–2:00 | HF + text | Zadar waterfront at sunset, stone steps down to the sea, islands on the horizon, a few people sitting. Title, credits: Grok · Grok Build · T3 Code. Small line: "Office scenes generated with Higgsfield. Product footage is our live app. All people and data are made up." | **VO:** "We build software for small firms in Croatia, and a brokerage on the coast has asked to see this on their own listings. Imploa, we'd like to build it with you." |

The VO is 255 words: about 1:54 at a relaxed ~140 words a minute, including the silent shot 8.

## What must work before recording (17:15 latest)
| Shot | Needs | Status at 16:36 |
|---|---|---|
| 3, 4 | Assign, bot-to-bot ask, draft, owner-only approval | ✅ verified 16:17 on the Grok CLI backend; T3 backend in code, not rerun |
| 5 | Audit → spec on the canvas | ✅ verified 16:25 (issues #3, #4) |
| 6 | Build → Grok Build → PR | ❓ code exists, not verified |
| 7 | Ship to `tools/` + bot reuses it | ❓ not verified |
| 9 | Engine-per-person setting visible in the UI | ❌ B3 (T3 front end) dropped at 16:41. Cut shot 9 and say its line over shot 8 instead |

Anything not working at 17:15 gets cut, not faked. Minimum cut: shots 1–5, 8, 10 (about 1:20).
If 6 works but 7 doesn't, end shot 6 on the PR and say "...opens a pull request" and stop there.

## Recording the VO so it sounds like a person
- Say the beats in your own words to a teammate sitting across from you. Two or three full takes; keep the best.
- Phone 20 cm away, small room with soft things in it. Keep your accent and natural pauses.
- Record it last, over the finished cut.

## Edit notes
- Record each screen shot separately at 1920×1080, browser zoom 125 %, mouse clicks visible.
- For role switches (Ivan → Ana → Marko), add a small name tag in the corner so viewers keep track.
- Speed up the waiting (bot turns, audit, Grok Build) with "4×" on screen. Real speed for clicks.
- One quiet track well under the voice, or just room tone.

---

# Producing the HF shots with Higgsfield

## Setup (≈ 3 min, needs you once)
Higgsfield is not installed yet. Either route works:
- **CLI + skills** (what the official Claude Code setup uses):
  `npm i -g @higgsfield/cli` → **you** run `higgsfield auth login` (browser sign-in) → `higgsfield account status` shows credits.
- **Hosted MCP:** `https://mcp.higgsfield.ai/mcp`, signs in with your Higgsfield account, no API key.

Budget: Seedance 2.5 costs 98 credits (≈ $4.90) per 15 s at 720p. 4 shots × 2–3 takes of 5–8 s comes to roughly $15–30.

## The pipeline: still first, then animate
Text-to-video alone gives the most "AI" look. Instead:
1. **Make a still for each shot.** For people use Soul 2.0 (`text2image_soul_v2`) or Soul Cinema (`soul_cinematic`); for places without people use Soul Location (`soul_location`). Pick the best still; this is cheap and fast.
2. **Keep Ana's face consistent:** feed Ana's chosen still as a reference to every later shot of her.
3. **Animate the still** with Seedance 2.5, image-to-video:
   ```bash
   higgsfield generate create seedance_2_5 --mode omni_reference --start-image ana_still.png \
     --prompt "$(cat shot1.txt)" --duration 7 --resolution 1080p --aspect_ratio 16:9 \
     --generate_audio false --wait
   ```
4. **Sound:** `--generate_audio false` on the video, then add real room tone, or generate it with
   `higgsfield generate create seed_audio --prompt "small quiet office, distant seagulls, soft keyboard" --wait`.

## What makes it look human (Higgsfield's own checklist)
- **Name the light source** ("low winter sun through a window on the left, warm desk lamp fill"), never "cinematic lighting".
- **Weight in motion:** the person shifts, leans, hesitates. Give them something to *do*.
- **The camera:** "patient handheld, gentle breathing sway, never gimbal-smooth, never digital jitter". Overdone shake looks fake.
- **Lens:** "35–50 mm, shallow depth of field, background soft". Film texture: "Kodak Vision3 250D, natural grain".
- **One continuous take,** real-time speed, no speed ramps. 5–8 s per shot.
- **Banned words:** "cinematic", "realistic", "high quality", "4K". They do nothing.
- **Avoid:** readable screens, close-ups of typing fingers, talking faces, crowds walking toward the camera.

## Prompts

**Shot 1: Ana reads the enquiry** (still with `soul_cinematic`, then Seedance)
```
SCENE: small real estate office in an old stone building in a Croatian coastal town, December morning.
CHARACTER: woman, about 35, dark hair tied back, grey knit sweater, reading glasses pushed up.
ACTION: she reads an email on a laptop seen from the side (screen angled away, unreadable), chin resting
on her hand, then sits up, pulls the glasses down and starts typing.
CAMERA: patient handheld at seated eye level, slow drift to the right, gentle breathing sway,
never gimbal-smooth, never digital jitter. 40 mm lens, shallow depth of field, background soft.
LIGHTING: low winter sun through a window on the left with a sliver of harbour visible, warm desk lamp fill,
dust in the light. Kodak Vision3 250D, fine natural grain.
FORMAT: single continuous take, real-time speed, no cuts.
LOCKS: same face, same sweater, light direction unchanged.
```

**Shot 2: Ivan in the doorway** (Ana's office still as a location reference)
```
SCENE: same office, wider. At the back, a small glass-walled office.
CHARACTER: man, about 55, short grey hair, navy quarter-zip sweater over a shirt, holding a coffee cup.
ACTION: he steps into the doorway of his glass office, leans a shoulder on the frame, takes a sip
and looks across the room toward a desk in the foreground (out of focus).
CAMERA: handheld from behind the foreground desk, slight sway, 50 mm, shallow depth of field.
LIGHTING: same window light from the left, his office lit by a warm desk lamp behind him.
FORMAT: single continuous take, real-time speed. Kodak Vision3 250D grain.
```

**Shot 8: relief** (start image = the last frame of shot 1, or Ana's still)
```
SAME SCENE AND CHARACTER as before, light slightly warmer, near noon.
ACTION: Ana closes the laptop lid halfway, picks up her coffee cup and leans back in the chair,
looking out the window at the harbour.
CAMERA: static on a tripod but with tiny handheld drift, 50 mm, shallow depth of field.
FORMAT: single continuous take, real-time speed.
```

**Shot 10: Zadar waterfront** (still with `soul_location`, then Seedance)
```
SCENE: Zadar waterfront promenade at sunset in winter, wide white stone steps going down into the sea,
islands low on the horizon, a few people sitting on the steps with their backs to camera.
CAMERA: slow handheld walk forward at chest height with natural footstep pulse, never gimbal-smooth.
LIGHTING: sun just above the islands, orange light on the water, long shadows on the stone.
FORMAT: single continuous take, real-time speed, 28 mm. Kodak Vision3 250D grain.
Leave the upper third of the frame calm for the title.
```

## Edit order
Generate HF shots now, since they don't depend on the build → record SCR shots after 17:00 freeze →
cut → VO on top → music low → export 1080p ≤ 2:00 → submit by 17:50.
