"""Concept demo video: Ivan talks to his voice agent, it delegates to Ana's agent, the audit ships a tool.

Pipeline from the microscopy hackathon's video skill (mic3-video): matplotlib scenes, scratch voices
from macOS `say`, ffmpeg assembly. The voices are placeholders (ElevenLabs or real people can replace them).

    cd video/concept && uv run --with matplotlib --with numpy python make.py
    -> build/concept.mp4   (build/ is not committed)
"""
import math
import os
import subprocess
import sys
import textwrap
import wave
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("OUT", HERE / "build"))
W, H, FPS, SR = 1920, 1080, 30, 24000

C = dict(bg="#0d1016", panel="#151922", panel2="#1c2130", line="#283044", text="#e9ecf2", muted="#8d96aa",
         dim="#566077", blue="#3b82f6", green="#22c55e", amber="#f5a524", red="#ef4444", violet="#8b5cf6")

# who: (say voice, rate, subtitle label, colour)
VOICES = {
    "vera": ("Samantha", 182, "VERA · Ivan's voice agent", C["violet"]),
    "ivan": ("Daniel", 172, "IVAN · director", C["text"]),
    "anabot": ("Karen", 182, "ANA'S AGENT", C["green"]),
    "ana": ("Moira", 172, "ANA · estate agent", C["text"]),
}

# The script. ("say", who, subtitle[, spoken]) | ("act", id, seconds) | ("log", text[, seconds]) | ("scene", name[, seconds])
EVENTS = [
    ("scene", "title", 4.0),
    ("scene", "ivan", 0.8),
    ("act", "mail1", 1.0),
    ("log", "gmail.watch(inbox) → new mail from Novak family"),
    ("act", "mail2", 0.9),
    ("log", "gmail.watch(inbox) → new mail from Horvat family"),
    ("log", "classify(2 mails) → buyer enquiry · seller enquiry"),
    ("act", "tag", 0.5),
    ("say", "vera", "Ivan, two new enquiries just came in. The Novaks want a two-bedroom flat in Zadar, €250,000, firm. "
                    "And the Horvats want to sell their house in Split.",
     "Ivan, two new enquiries just came in. The Novaks want a two-bedroom flat in Zadar, two hundred and fifty "
     "thousand euros, firm. And the Horvats want to sell their house in Split."),
    ("say", "ivan", "Who can take the Zadar one? Whose work wraps up soon?"),
    ("log", "team_status() → asking each person's agent for open tasks"),
    ("act", "team", 1.2),
    ("act", "reco", 0.0),
    ("say", "vera", "Ana finishes the Kovač viewing at three today, then her week is clear. Marko has five open tasks "
                    "until Monday. I'd give it to Ana.",
     "Ana finishes the Kovach viewing at three today, then her week is clear. Marko has five open tasks "
     "until Monday. I'd give it to Ana."),
    ("say", "ivan", "Give it to Ana. I'll take the Split house myself."),
    ("log", "assign_task(to=ana, enquiry=novak-zadar, budget≤€250k)"),
    ("act", "assign", 1.6),
    ("log", "t3.thread(ana-agent) ← new task   [Grok Build · grok-4.7]"),
    ("say", "vera", "Done. Ana's agent already has it."),
    ("scene", "ana", 0.8),
    ("act", "ana_task", 1.0),
    ("log", "drive.search(listings, city=Zadar, beds=2, max=€250k) → 3 matches"),
    ("act", "matches", 1.0),
    ("log", "ask(marko-agent, 'Is the garage at L104 included?')"),
    ("act", "ask", 0.9),
    ("log", "marko-agent → 'Yes, garage included.' (lowest price withheld)"),
    ("act", "answer", 0.6),
    ("log", "draft_reply(novak) → waiting for Ana's approval"),
    ("act", "draft", 0.8),
    ("say", "anabot", "Ana, three flats fit the Novaks' budget. Marko's agent confirmed the garage on L104. "
                      "Your reply is drafted and needs your approval.",
     "Ana, three flats fit the Novaks' budget. Marko's agent confirmed the garage on L one oh four. "
     "Your reply is drafted, and needs your approval."),
    ("say", "ana", "Perfect. Send it."),
    ("act", "click_approve", 1.3),
    ("log", "approve(by=ana) ✓ → email sent to Novak family"),
    ("scene", "ivan2", 0.8),
    ("log", "audit(week) → listings searched by hand 11×, 3 budget rules"),
    ("act", "spec", 0.6),
    ("say", "vera", "One more thing, Ivan. This week the agents searched the listings by hand eleven times, each a bit "
                    "differently. I wrote a spec for one shared listing matcher."),
    ("say", "ivan", "Good. Build it."),
    ("act", "click_build", 1.0),
    ("log", "github: issue #3 → Grok Build worktree spec-3"),
    ("act", "building", 3.2),
    ("log", "github: PR #7 opened · 4 files · 12 tests passing"),
    ("act", "pr", 0.5),
    ("say", "vera", "Grok Build opened the pull request. All twelve tests pass."),
    ("say", "ivan", "Ship it."),
    ("act", "click_ship", 1.0),
    ("log", "merge PR #7 → tool listing_matcher live for every agent"),
    ("say", "vera", "Shipped. From now on every agent in the office uses it."),
    ("act", "outro", 1.2),
    ("scene", "end", 7.0),
]


# ---------------------------------------------------------------- audio + timeline
def synth(i, who, text):
    voice, rate = VOICES[who][:2]
    aiff, wav = OUT / f"line_{i:02d}.aiff", OUT / f"line_{i:02d}.wav"
    subprocess.run(["say", "-v", voice, "-r", str(rate), "-o", str(aiff), text], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(aiff), "-ar", str(SR), "-ac", "1", str(wav)], check=True)
    with wave.open(str(wav)) as f:
        return np.frombuffer(f.readframes(f.getnframes()), dtype=np.int16).astype(np.float32) / 32768


def build_timeline():
    OUT.mkdir(parents=True, exist_ok=True)
    t, cur = 0.0, None
    scenes, acts, logs, lines, clips = [], {}, [], [], []
    for ev in EVENTS:
        kind = ev[0]
        if kind == "scene":
            cur = ev[1]
            scenes.append((t, cur))
            t += ev[2] if len(ev) > 2 else 0.6
        elif kind == "act":
            acts[ev[1]] = t
            t += ev[2]
        elif kind == "log":
            logs.append((t, cur, ev[1]))
            t += ev[2] if len(ev) > 2 else 0.85
        elif kind == "say":
            audio = synth(len(lines), ev[1], ev[3] if len(ev) > 3 else ev[2])
            dur = len(audio) / SR
            lines.append((t, dur, ev[1], ev[2]))
            clips.append((t, audio))
            t += dur + 0.35
    total = t
    mix = np.zeros(int((total + 1) * SR), dtype=np.float32)
    for start, audio in clips:
        i = int(start * SR)
        mix[i:i + len(audio)] += audio
    mix *= 0.9 / max(1e-6, np.abs(mix).max())
    with wave.open(str(OUT / "voice.wav"), "wb") as f:
        f.setnchannels(1), f.setsampwidth(2), f.setframerate(SR)
        f.writeframes((mix * 32767).astype(np.int16).tobytes())
    n = int(total * FPS)
    hop = SR // FPS
    env = np.array([np.sqrt(np.mean(mix[i * hop:(i + 1) * hop] ** 2)) for i in range(n)])
    env = np.clip(env / max(1e-6, np.percentile(env[env > 0], 95)), 0, 1)
    return dict(total=total, scenes=scenes, acts=acts, logs=logs, lines=lines, env=env.tolist())


# ---------------------------------------------------------------- drawing
TL, ax, T = None, None, 0.0


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def since(k):
    return T - TL["acts"][k]


def on(k, d=0.0):
    return since(k) >= d


def box(x, y, w, h, fc, ec=None, r=14, lw=0, alpha=1.0, z=1):
    from matplotlib.patches import FancyBboxPatch
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec or fc,
                                lw=lw, alpha=alpha, zorder=z))


def txt(x, y, s, size=15, color=None, weight="normal", ha="left", va="top", alpha=1.0, mono=False, z=5):
    kw = dict(fontfamily=["Menlo", "DejaVu Sans Mono"]) if mono else {}
    ax.text(x, y, s, fontsize=size, color=color or C["text"], fontweight=weight, ha=ha, va=va, alpha=alpha,
            zorder=z, **kw)


def circle(x, y, r, fc, alpha=1.0, z=3, ec=None, lw=0):
    from matplotlib.patches import Circle
    ax.add_patch(Circle((x, y), r, fc=fc, ec=ec or fc, lw=lw, alpha=alpha, zorder=z))


def cursor(x, y, click=None):
    from matplotlib.patches import Polygon
    if click is not None and 0 <= click <= 1:
        circle(x, y, 12 + 46 * click, C["text"], alpha=0.35 * (1 - click), z=19)
    pts = [(0, 0), (0, 34), (9, 26), (16, 42), (22, 39), (15, 24), (27, 24)]
    ax.add_patch(Polygon([(x + a, y + b) for a, b in pts], closed=True, fc="white", ec="black", lw=1.5, zorder=20))


def click_anim(act, target, start=(1120, 980)):
    """Cursor glides to target during the first 0.7 s of act, clicks at 0.75 s. Returns True once clicked."""
    if not on(act) or since(act) > 2.0:
        return on(act, 0.75)
    u = ease(since(act) / 0.7)
    x, y = start[0] + (target[0] - start[0]) * u, start[1] + (target[1] - start[1]) * u
    c = (since(act) - 0.75) / 0.5
    cursor(x, y, c if c >= 0 else None)
    return on(act, 0.75)


def button(x, y, w, h, label, colour, done=None):
    if done:
        box(x, y, w, h, C["green"], r=12, z=6)
        txt(x + w / 2, y + h / 2, done, 17, "white", "bold", ha="center", va="center", z=7)
    else:
        box(x, y, w, h, colour, r=12, z=6)
        txt(x + w / 2, y + h / 2, label, 17, "white", "bold", ha="center", va="center", z=7)


def current_scene():
    name, start = TL["scenes"][0][1], 0
    for s, n in TL["scenes"]:
        if s <= T:
            name, start = n, s
    return name, start


def current_line():
    for start, dur, who, text in TL["lines"]:
        if start <= T < start + dur + 0.2:
            return who, text
    return None, None


# --- frame parts
PEOPLE = [("ivan", "Ivan", "Director", C["violet"]), ("ana", "Ana", "Estate agent", C["green"]),
          ("marko", "Marko", "Estate agent", C["amber"])]
PY = {"ivan": 150, "ana": 300, "marko": 450}


def topbar(user):
    box(0, 0, W, 64, C["panel"], r=0)
    circle(40, 32, 11, C["blue"], z=4)
    txt(64, 32, "Brokerage HQ", 19, weight="bold", va="center")
    txt(262, 32, "a shared workspace for people and their agents  ·  no terminal", 14, C["muted"], va="center")
    label = {"ivan": "Ivan · director", "ana": "Ana · estate agent"}[user]
    box(1620, 14, 276, 36, C["panel2"], r=18)
    txt(1758, 32, "signed in: " + label, 13, C["muted"], ha="center", va="center")


def sidebar(user, scene):
    box(24, 88, 320, 968, C["panel"], r=18)
    txt(48, 108, "PEOPLE & THEIR AGENTS", 12, C["muted"], weight="bold")
    shipped = scene == "ivan2" and on("click_ship", 0.9)
    for key, name, role, col in PEOPLE:
        y = PY[key]
        sel = key == user
        box(40, y, 288, 130, C["panel2"] if sel else C["panel"], ec=col if sel else C["line"], lw=2 if sel else 1, r=14)
        circle(88, y + 48, 26, col, z=4)
        txt(88, y + 48, name[0], 20, "white", "bold", ha="center", va="center", z=6)
        txt(128, y + 26, name, 18, weight="bold")
        txt(128, y + 52, role, 13, C["muted"])
        status, scol = agent_status(key, scene)
        circle(60, y + 101, 5, scol, z=4)
        txt(74, y + 101, status, 12.5, scol, va="center")
        if shipped:
            a = ease((since("click_ship") - 0.9) / 0.5)
            box(214, y + 14, 104, 24, C["green"], r=12, alpha=0.2 * a, z=4)
            txt(266, y + 26, "+ listing_matcher", 9.5, C["green"], ha="center", va="center", alpha=a, z=5)
    # badge on Ana after the assignment lands
    if scene == "ivan" and on("assign", 1.3):
        a = ease((since("assign") - 1.3) / 0.3)
        box(250, PY["ana"] + 14, 66, 26, C["amber"], r=13, alpha=a, z=6)
        txt(283, PY["ana"] + 27, "1 new", 11, "black", "bold", ha="center", va="center", alpha=a, z=7)
    # agent-to-agent question between Ana and Marko
    if scene == "ana" and on("ask") and not on("answer", 1.2):
        u = ease(since("ask") / 0.6)
        ys, ye = PY["ana"] + 80, PY["marko"] + 50
        xs = np.linspace(0, 1, 40)
        px = 320 + 70 * np.sin(np.pi * xs)
        py = ys + (ye - ys) * xs
        k = max(2, int(40 * u))
        col = C["green"] if not on("answer") else C["amber"]
        ax.plot(px[:k], py[:k], color=col, lw=3, ls=(0, (4, 4)), zorder=8)
        txt(400, (ys + ye) / 2, "agent ↔ agent", 12, col, weight="bold", va="center", z=9)
    y = 640
    box(40, y, 288, 120, C["panel"], ec=C["line"], lw=1, r=14)
    txt(60, y + 22, "anpit · software partner", 15, weight="bold")
    txt(60, y + 52, "turns repeated work into tools", 12.5, C["muted"])
    building = scene == "ivan2" and on("click_build", 0.75) and not on("click_ship", 0.9)
    txt(60, y + 84, "Grok Build: building PR…" if building else "Grok Build: ready", 12.5,
        C["amber"] if building else C["muted"])
    txt(48, 1020, "Agents: T3 Code threads on Grok Build · Voice: Percept-1 (Mazed)", 10.5, C["dim"])


def agent_status(key, scene):
    if key == "ivan":
        return ("Vera: listening", C["violet"]) if scene in ("ivan", "ivan2") else ("Vera: idle", C["muted"])
    if key == "ana":
        if scene == "ivan":
            return ("agent: 1 new task", C["amber"]) if on("assign", 1.3) else ("agent: 2 open tasks", C["muted"])
        if scene == "ana":
            return ("agent: done ✓", C["green"]) if on("click_approve", 0.8) else ("agent: working…", C["green"])
        return ("agent: idle", C["muted"])
    if scene == "ana" and on("ask") and not on("answer", 1.2):
        return ("agent: answering Ana's agent", C["amber"])
    return ("agent: 5 open tasks", C["muted"])


def voice_panel(scene):
    box(368, 88, 864, 488, C["panel"], r=18)
    if scene == "ana":
        head, sub, col = "ANA'S AGENT", "T3 thread on Grok Build (grok-4.7) · reads Drive, talks to other agents", C["green"]
    else:
        head, sub, col = "VERA · voice agent on Ivan's computer", "Percept-1 by Mazed · hears, sees, uses tools", C["violet"]
    txt(392, 108, head, 15, col, "bold")
    txt(392, 134, sub, 12.5, C["muted"])
    who, text = current_line()
    env = TL["env"][min(len(TL["env"]) - 1, int(T * FPS))]
    agent_talking = who in ("vera", "anabot")
    cx, cy = 800, 262
    level = env if agent_talking else 0.08 * (1 + math.sin(T * 2.2))
    for k in range(3, 0, -1):
        circle(cx, cy, 62 + k * 18 + level * 40 * k, col, alpha=0.07 + 0.03 * (3 - k), z=2)
    circle(cx, cy, 62 + level * 16, col, alpha=0.95, z=3)
    # waveform bars for whoever is speaking
    if who:
        wcol = VOICES[who][3]
        for i in range(36):
            h = 4 + env * 46 * (0.45 + 0.55 * abs(math.sin(i * 1.7 + T * 11)))
            x = 800 - 36 * 7 + i * 14
            box(x, 382 - h / 2, 8, h, wcol, r=3, z=4, alpha=0.9)
        label, lcol = VOICES[who][2], VOICES[who][3]
        txt(392, 420, label, 13, lcol, "bold")
        for i, line in enumerate(textwrap.wrap(text, 62)[:4]):
            txt(392, 446 + i * 30, line, 19.5)
    else:
        txt(800, 382, "listening…" if scene != "ana" else "working…", 14, C["dim"], ha="center", va="center")


def log_panel(scene, scene_start):
    box(368, 600, 864, 456, C["panel"], r=18)
    txt(392, 620, "AGENT ACTIVITY · every tool call is visible", 12, C["muted"], "bold")
    rows = [(s, text) for s, sc, text in TL["logs"] if sc == scene and s <= T]
    rows = rows[-9:]
    for i, (s, text) in enumerate(rows):
        n = int(len(text) * clamp((T - s) / 0.45))
        newest = i == len(rows) - 1
        y = 660 + i * 42
        txt(392, y, "›", 16, C["blue"], "bold", mono=True)
        head, _, tail = text[:n].partition("→")
        txt(416, y, head, 14.5, C["text"] if newest else C["muted"], mono=True)
        if _:
            off = 416 + len(head) * 12.1
            txt(off, y, "→" + tail, 14.5, C["green"] if newest else C["muted"], mono=True)


def panel(title, sub=None):
    box(1256, 88, 640, 968, C["panel"], r=18)
    txt(1280, 108, title, 15, weight="bold")
    if sub:
        txt(1280, 134, sub, 12.5, C["muted"])


def mail(y, frm, subj, snip, tag=None, tagcol=None, hi=False, alpha=1.0, dx=0):
    box(1276 + dx, y, 600, 120, C["panel2"], ec=C["blue"] if hi else C["line"], lw=2 if hi else 1, r=12, alpha=alpha, z=2)
    txt(1298 + dx, y + 18, frm, 15, weight="bold", alpha=alpha)
    txt(1298 + dx, y + 46, subj, 14, alpha=alpha)
    txt(1298 + dx, y + 76, snip, 12.5, C["muted"], alpha=alpha)
    if tag:
        box(1730 + dx, y + 14, 132, 26, tagcol, r=13, alpha=0.2 * alpha, z=3)
        txt(1796 + dx, y + 27, tag, 10.5, tagcol, "bold", ha="center", va="center", alpha=alpha, z=4)


def right_ivan():
    if not on("team"):
        panel("Inbox", "Gmail · watched by Vera for new offers")
        m1, m2 = ease(since("mail1") / 0.4), ease(since("mail2") / 0.4)
        tag = on("tag")
        y0 = 170
        if m2 > 0:
            mail(y0, "Horvat family", "Selling our family house in Split", "“…we'd like a valuation before spring…”",
                 "SELLER" if tag else None, C["amber"], hi=True, alpha=m2, dx=60 * (1 - m2))
        if m1 > 0:
            mail(y0 + 134 * m2, "Novak family", "Two-bed flat in Zadar?", "“…our budget is €250,000, not a cent more…”",
                 "BUYER" if tag else None, C["blue"], hi=True, alpha=m1, dx=60 * (1 - m1))
        base = y0 + 134 * (m1 + m2)
        mail(base, "Kovač", "Viewing confirmed for 15:00", "“See you at the flat in Diklo.”", alpha=0.55)
        mail(base + 134, "Porezna uprava", "Q4 reminder", "Automated message", alpha=0.4)
        return
    panel("Team load", "live, from each person's agent")
    u = ease(since("team") / 0.8)
    added = on("assign", 1.3)
    rows = [("Ana", 3 if added else 2, C["green"],
             "3 open · Novak enquiry added" if added else "2 open · free from 15:00 today"),
            ("Marko", 5, C["red"], "5 open · busy until Monday"),
            ("Ivan", 3, C["blue"], "3 open")]
    reco = on("reco") and not on("assign", 1.3)
    for i, (name, n, col, label) in enumerate(rows):
        y = 180 + i * 130
        if i == 0 and reco:
            box(1272, y - 12, 608, 110, col, r=14, alpha=0.10 + 0.05 * math.sin(T * 5), z=1)
        txt(1290, y, name, 17, weight="bold", z=3)
        txt(1860, y, label, 13, col, ha="right", z=3)
        box(1290, y + 40, 570, 20, C["panel2"], r=10, z=2)
        box(1290, y + 40, 570 * n / 6 * u, 20, col, r=10, z=3)
    if not on("assign", 1.5):
        k = ease(since("assign") / 1.3) if on("assign") else 0
        x = 1276 + (60 - 1276) * k
        y = 600 + (PY["ana"] + 20 - 600) * k
        s = 1 - 0.45 * k
        box(x, y, 600 * s, 130 * s, C["panel2"], ec=C["blue"], lw=2, r=12, alpha=1 - 0.6 * k, z=10)
        txt(x + 22 * s, y + 20 * s, "UNASSIGNED", 11 * s + 2, C["amber"], "bold", z=11)
        txt(x + 22 * s, y + 50 * s, "Novak family · 2-bed flat in Zadar", 16 * s + 2, weight="bold", z=11)
        txt(x + 22 * s, y + 84 * s, "budget ≤ €250,000 (firm)", 13 * s + 2, C["muted"], z=11)


def right_ana():
    panel("Ana's tasks", "her agent works these; Ana approves what leaves the office")
    if on("ana_task"):
        a = ease(since("ana_task") / 0.4)
        box(1276, 170, 600, 120, C["panel2"], ec=C["amber"], lw=2, r=12, alpha=a)
        txt(1298, 188, "NEW · from Ivan, via Vera", 11, C["amber"], "bold", alpha=a)
        txt(1298, 214, "Novak family — 2-bed flat in Zadar", 17, weight="bold", alpha=a)
        txt(1298, 248, "budget ≤ €250,000 (firm) · reply today", 13, C["muted"], alpha=a)
    if on("matches"):
        txt(1280, 314, "3 MATCHES · Google Drive › listings", 11.5, C["muted"], "bold")
        flats = [("L104", "Bili Brig · 68 m²", "€239,000"), ("L117", "Voštarnica · 61 m²", "€248,000"),
                 ("L122", "Diklo · 64 m²", "€231,000")]
        for i, (code, where, price) in enumerate(flats):
            a = ease((since("matches") - 0.2 * i) / 0.3)
            y = 344 + i * 62
            box(1276, y, 600, 52, C["panel2"], r=10, alpha=a)
            txt(1296, y + 26, code, 14, C["blue"], "bold", va="center", alpha=a, mono=True)
            txt(1370, y + 26, where, 14, va="center", alpha=a)
            txt(1700, y + 26, price, 14, va="center", ha="right", alpha=a)
            if i == 0 and on("answer"):
                txt(1856, y + 26, "garage ✓", 12.5, C["green"], "bold", va="center", ha="right")
            elif i == 0 and on("ask"):
                txt(1856, y + 26, "garage?", 12.5, C["amber"], va="center", ha="right")
    if on("draft"):
        a = ease(since("draft") / 0.4)
        sent = click_anim("click_approve", (1420, 868))
        box(1276, 560, 600, 360, C["panel2"], ec=C["green"] if sent else C["line"], lw=2 if sent else 1, r=12, alpha=a)
        txt(1298, 580, "SENT" if sent else "DRAFT REPLY · waiting for Ana", 11, C["green"] if sent else C["amber"], "bold",
            alpha=a)
        txt(1298, 610, "To: Novak family", 13, C["muted"], alpha=a)
        txt(1298, 636, "Three flats in Zadar within your budget", 16, weight="bold", alpha=a)
        body = ["Dear Mr and Mrs Novak, we found three two-bedroom", "flats under €250,000. L104 in Bili Brig includes",
                "a garage. Would Saturday suit you for viewings?", "Kind regards, Ana"]
        for i, b in enumerate(body):
            txt(1298, 676 + i * 28, b, 13.5, C["text"], alpha=a * 0.9)
        button(1290, 840, 260, 56, "Approve & send", C["blue"], "Sent ✓" if sent else None)
        txt(1570, 868, "only Ana can approve this", 12, C["muted"], va="center", alpha=a)


def right_ivan2():
    panel("Shared canvas", "specs the weekly audit found · built by anpit with Grok Build")
    if on("spec"):
        a = ease(since("spec") / 0.4)
        built = on("click_build", 0.75)
        box(1276, 170, 600, 310, C["panel2"], ec=C["violet"], lw=2, r=12, alpha=a)
        box(1298, 188, 92, 26, C["violet"], r=13, alpha=0.25 * a)
        txt(1344, 201, "SPEC #3", 11, C["violet"], "bold", ha="center", va="center", alpha=a)
        txt(1298, 228, "Shared listing matcher", 20, weight="bold", alpha=a)
        for i, b in enumerate(["listings searched by hand 11× this week", "2 agents, 3 different budget rules",
                               "→ one tested tool every agent can call"]):
            txt(1310, 272 + i * 32, "•  " + b, 14, C["text"] if i < 2 else C["green"], alpha=a)
        if not built:
            button(1290, 400, 330, 56, "Build with Grok Build", C["blue"])
        elif not on("pr"):
            box(1290, 400, 330, 56, C["amber"], r=12, z=6)
            txt(1455, 428, "Building…", 17, "black", "bold", ha="center", va="center", z=7)
        else:
            box(1290, 400, 330, 56, C["green"], r=12, z=6)
            txt(1455, 428, "Built ✓", 17, "white", "bold", ha="center", va="center", z=7)
        click_anim("click_build", (1455, 428))
    if on("building"):
        steps = ["worktree spec-3 from main", "write listing_matcher.py", "write 12 tests · run them",
                 "open pull request #7"]
        txt(1280, 512, "GROK BUILD · live", 11.5, C["amber"], "bold")
        prog = clamp(since("building") / 3.0)
        box(1280, 540, 590, 10, C["panel2"], r=5)
        box(1280, 540, 590 * prog, 10, C["amber"] if prog < 1 else C["green"], r=5, z=2)
        for i, s in enumerate(steps):
            done = since("building") > 0.7 * (i + 1)
            active = not done and since("building") > 0.7 * i
            txt(1290, 570 + i * 34, ("✓  " if done else "…  " if active else "·  ") + s, 14,
                C["green"] if done else C["text"] if active else C["dim"], mono=True)
    if on("pr"):
        a = ease(since("pr") / 0.4)
        live = on("click_ship", 0.75)
        box(1276, 730, 600, 230, C["panel2"], ec=C["green"] if live else C["line"], lw=2 if live else 1, r=12, alpha=a)
        txt(1298, 750, "PULL REQUEST #7 · github.com", 11, C["muted"], "bold", alpha=a)
        txt(1298, 778, "Add listing_matcher (spec #3)", 18, weight="bold", alpha=a)
        txt(1298, 814, "+212 −0 · 4 files · 12 tests passing ✓", 14, C["green"], alpha=a, mono=True)
        button(1290, 870, 200, 56, "Ship", C["blue"], "Live ✓" if live else None)
        txt(1510, 898, "every agent can use it" if live else "merge + sync tools to all agents", 13,
            C["green"] if live else C["muted"], va="center", alpha=a)
        click_anim("click_ship", (1390, 898))


def title_card():
    u = ease(T / 0.8)
    txt(160, 380, "Everyone in the office gets an agent.", 54, weight="bold", alpha=u)
    txt(160, 470, "The agents notice repeated work. Grok Build turns it into tools.", 28, C["muted"], alpha=u)
    box(160, 560, 8, 120, C["blue"], r=4, alpha=u)
    txt(190, 572, "Concept demo · Grok Build Hackathon Vienna · 18 Dec 2026", 18, C["muted"], alpha=u)
    txt(190, 610, "A small estate agency on the Croatian coast. Names and data are made up.", 18, C["muted"], alpha=u)


def end_card(start):
    u = lambda k: ease((T - start - 0.5 * k) / 0.6)  # noqa: E731
    lines = [("Every person gets an agent.", C["text"]), ("Agents talk to each other and ask before acting.", C["text"]),
             ("The audit spots repeated work.", C["text"]), ("Grok Build turns it into a tool. No terminal.", C["green"])]
    for i, (s, col) in enumerate(lines):
        txt(160, 300 + i * 78, s, 40, col, "bold", alpha=u(i))
    txt(160, 660, "Grok Build (grok-4.7) · Percept-1 voice by Mazed · T3 Code · Google Drive · GitHub", 18, C["muted"],
        alpha=u(4))
    txt(160, 700, "github.com/pitfa19/grok-vienna-hackathon", 18, C["blue"], alpha=u(4))
    txt(160, 760, "Concept video: scripted flow, scratch voices, made-up people.", 14, C["dim"], alpha=u(5))


def draw_frame(t):
    global T
    T = t
    ax.clear()
    ax.set_xlim(0, W)
    ax.set_ylim(H, 0)
    ax.axis("off")
    ax.add_patch(__import__("matplotlib").patches.Rectangle((0, 0), W, H, fc=C["bg"], zorder=0))
    scene, start = current_scene()
    if scene == "title":
        title_card()
    elif scene == "end":
        end_card(start)
    else:
        user = "ana" if scene == "ana" else "ivan"
        topbar(user)
        sidebar(user, scene)
        voice_panel(scene)
        log_panel(scene, start)
        {"ivan": right_ivan, "ana": right_ana, "ivan2": right_ivan2}[scene]()
    fade = 1 - clamp((t - start) / 0.4)
    if fade > 0 and start > 0:
        ax.add_patch(__import__("matplotlib").patches.Rectangle((0, 0), W, H, fc=C["bg"], alpha=fade, zorder=30))


def render_chunk(args):
    global TL, ax
    idx, f0, f1, tl = args
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = ["Helvetica Neue", "DejaVu Sans"]
    TL = tl
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    out = OUT / f"chunk_{idx:02d}.mp4"
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
                             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
                             "-preset", "veryfast", str(out)], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        draw_frame(f / FPS)
        fig.canvas.draw()
        proc.stdin.write(bytes(fig.canvas.buffer_rgba()))
    proc.stdin.close()
    proc.wait()
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tl = build_timeline()
    n = int(tl["total"] * FPS)
    only = os.environ.get("FRAME")  # FRAME=12.5 renders one still to build/still.png for checking
    if only:
        global TL, ax
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        plt.rcParams["font.family"] = ["Helvetica Neue", "DejaVu Sans"]
        TL = tl
        fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
        ax = fig.add_axes([0, 0, 1, 1])
        for s in only.split(","):
            draw_frame(float(s))
            fig.savefig(OUT / f"still_{s}.png")
        print("stills written;", f"total {tl['total']:.1f} s")
        return
    workers = os.cpu_count() or 4
    step = math.ceil(n / workers)
    jobs = [(i, i * step, min(n, (i + 1) * step), tl) for i in range(workers) if i * step < n]
    with Pool(len(jobs)) as pool:
        chunks = pool.map(render_chunk, jobs)
    (OUT / "concat.txt").write_text("".join(f"file '{c.name}'\n" for c in chunks))
    final = OUT / "concept.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(OUT / "concat.txt"),
                    "-i", str(OUT / "voice.wav"), "-filter_complex", "[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,apad[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest",
                    str(final)], check=True)
    print(f"{final}  {tl['total']:.1f} s")


if __name__ == "__main__":
    sys.exit(main())
