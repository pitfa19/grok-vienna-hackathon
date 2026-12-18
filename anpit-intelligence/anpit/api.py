"""anpit intelligence side service: what the rail and the canvas need that T3 Code does not serve to a page.

  GET  /team                 people, the machine each bot runs on, and the devices connected to each instance
  GET  /specs                specs written by the admin bot's audit (admin instance only shows them)
  POST /audit                asks the admin bot to audit the team's chats and write specs
  GET  /voice?person=ana     a small voice page: Mazed Percept-1 over LiveKit, talking to that person's bot

Run:  cd voice && uv run --with fastapi --with uvicorn ../anpit-intelligence/anpit/api.py
Demo service: no login of its own, bind it to a private network only.
"""
import json, os, secrets, subprocess, time, urllib.request
from pathlib import Path

import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from livekit import api as lk

REPO = Path(__file__).resolve().parents[2]
load_dotenv(REPO / ".env")
HOMES = Path(os.environ.get("ANPIT_HOME", Path.home() / ".anpit"))
T3 = ["node", str(REPO / "anpit-intelligence/apps/server/dist/bin.mjs")]
PORTS = {"ivan": 4101, "ana": 4102, "marko": 4103, "fabijan": 4104}
ADMIN = "ivan"

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
_cache = {"at": 0.0, "team": []}


def people():
    return json.loads((HOMES / "people.json").read_text())["people"]


def machine_of(port):
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/.well-known/t3/environment", timeout=1.5) as r:
            return json.loads(r.read()).get("label")
    except Exception:
        return None


def devices_of(home):
    """Browsers and machines signed in to this instance, from T3's own session list."""
    try:
        out = subprocess.run(T3 + ["auth", "session", "list", "--base-dir", home, "--json"],
                             capture_output=True, text=True, timeout=15).stdout
        sessions = json.loads(out[out.index("["):])
    except Exception:
        return []
    seen, devices = set(), []
    for s in sessions:
        c = s.get("client") or {}
        label = c.get("label") or "browser"
        if label in seen or label in ("demo recording", "t3 thread cli"):  # recording browser and the setup CLI are not team devices
            continue
        seen.add(label)
        ip = c.get("ipAddress") or ""
        devices.append({"label": label, "via": "ssh or local" if ip.startswith("127.") else "private network"})
    return devices


@app.get("/team")
def team():
    if time.time() - _cache["at"] > 4:
        rows = []
        for key, p in people().items():
            if key not in PORTS:
                continue
            machine = machine_of(PORTS[key])
            rows.append({"key": key, "name": p["name"], "role": p["role"] + (" · admin" if key == ADMIN else ""),
                         "port": PORTS[key], "machine": machine, "online": machine is not None,
                         "devices": devices_of(p["home"]) if machine else []})
        _cache.update(at=time.time(), team=rows)
    return _cache["team"]


@app.get("/specs")
def specs():
    out = []
    for f in sorted((REPO / "workspaces" / ADMIN / "specs").glob("*.md"), key=lambda f: f.stat().st_mtime, reverse=True):
        body = f.read_text()
        title = next((l.lstrip("# ").strip() for l in body.splitlines() if l.startswith("#")), f.stem)
        out.append({"id": f.stem, "title": title, "body": body, "written": time.strftime("%H:%M", time.localtime(f.stat().st_mtime))})
    return out


@app.get("/todo")
def todo(person: str):
    """The person's to-do list, kept by their bot in todo.md. A delegated task shows up here."""
    if person not in people():
        raise HTTPException(404, "unknown person")
    f = REPO / "workspaces" / person / "todo.md"
    items = []
    for line in (f.read_text().splitlines() if f.exists() else []):
        t = line.strip()
        if t.startswith(("- [ ]", "- [x]", "- [X]")):
            text = t[5:].strip()
            sender = ""
            if text.endswith(")") and "(from " in text:
                text, sender = text[:-1].rsplit("(from ", 1)
            items.append({"done": t[3] in "xX", "text": text.strip(), "from": sender.strip()})
    return items


@app.post("/audit")
def audit():
    me = people()[ADMIN]
    subprocess.Popen(T3 + ["thread", "send", "--base-dir", me["home"], me["thread"],
                           "Run an audit of the team's recent work now and write or update the specs for missing tools."],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return {"ok": True}


@app.get("/voice-token")
def voice_token(person: str):
    if person not in people():
        raise HTTPException(404, "unknown person")
    room = f"anpit-{person}-{secrets.token_hex(3)}"
    token = (lk.AccessToken(os.environ["LIVEKIT_API_KEY"], os.environ["LIVEKIT_API_SECRET"])
             .with_identity(f"{person}-{secrets.token_hex(2)}").with_name(people()[person]["name"])
             .with_grants(lk.VideoGrants(room_join=True, room=room)).to_jwt())
    return {"url": os.environ["LIVEKIT_URL"], "token": token, "room": room}


VOICE_PAGE = """<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
 html,body{margin:0;height:100%;background:#0a0a0b;color:#e7e7e7;font:11px/1 ui-monospace,"SF Mono",Menlo,Consolas,monospace}
 .box{height:100%;display:flex;flex-direction:column}
 pre{flex:1;margin:0;padding:10px 0 0;overflow:hidden;text-align:center;font:9px/9px ui-monospace,Menlo,monospace;letter-spacing:1px;color:#f2f2f2;white-space:pre}
 .bar{border-top:1px solid #2a2a2c;padding:9px 10px;display:flex;align-items:center;gap:8px}
 .who{flex:1;min-width:0}
 #who{display:block;font-size:11px;letter-spacing:.08em;text-transform:uppercase;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
 #s{display:block;margin-top:4px;color:#8a8a8d;font-size:10px;letter-spacing:.06em;text-transform:uppercase;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
 button{background:#f2f2f2;color:#0a0a0b;border:0;border-radius:2px;padding:7px 10px;font:inherit;font-size:10px;letter-spacing:.08em;text-transform:uppercase;cursor:pointer}
</style></head><body><div class="box">
 <pre id="f"></pre>
 <div class="bar"><div class="who"><span id="who"></span><span id="s">connecting</span></div><button id="end">End</button></div>
</div>
<script>
  // The field draws at once, before the call library has loaded.
  const person = new URLSearchParams(location.search).get('person') || 'ivan';
  const s = document.getElementById('s'), field = document.getElementById('f');
  document.getElementById('who').textContent = person + "'s bot / percept-1";
  // The field: rows of characters whose weight follows two travelling waves. The bot's voice lifts the
  // middle band, your voice lifts the edges, silence lets it settle into dots.
  const RAMP = ' .:-=+*#%@', COLS = 30, ROWS = 22;
  let bot = 0, you = 0, botT = 0, youT = 0, t = 0;
  setInterval(() => {
    bot += (botT - bot) * 0.25; you += (youT - you) * 0.25; t += 0.09 + bot * 0.25 + you * 0.12;
    let out = '';
    for (let y = 0; y < ROWS; y++) {
      const dy = (y - ROWS / 2) / (ROWS / 2);
      for (let x = 0; x < COLS; x++) {
        const dx = (x - COLS / 2) / (COLS / 2);
        const wave = Math.sin(x * 0.42 + t) * Math.cos(y * 0.5 - t * 0.7) * 0.5 + 0.5;
        const centre = Math.max(0, 1 - Math.hypot(dx, dy * 1.2));
        const edge = Math.abs(dx);
        const v = 0.10 + wave * (0.10 + centre * bot * 1.5 + edge * you * 1.1) + centre * bot * 0.35;
        out += RAMP[Math.max(0, Math.min(RAMP.length - 1, Math.floor(v * RAMP.length)))];
      }
      out += String.fromCharCode(10);
    }
    field.textContent = out;
  }, 70);
</script>
<script src="https://cdn.jsdelivr.net/npm/livekit-client@2/dist/livekit-client.umd.min.js"></script>
<script>
(async () => {
  try {
    const tk = await (await fetch('voice-token?person=' + person)).json();
    const room = new LivekitClient.Room();
    room.on(LivekitClient.RoomEvent.TrackSubscribed, (track) => { if (track.kind === 'audio') document.body.appendChild(track.attach()); });
    room.on(LivekitClient.RoomEvent.ActiveSpeakersChanged, (sp) => {
      const agent = sp.find(p => !p.isLocal), me = sp.find(p => p.isLocal);
      botT = agent ? Math.min(1, agent.audioLevel * 2.2 + 0.25) : 0; youT = me ? Math.min(1, me.audioLevel * 2.2 + 0.25) : 0;
      s.textContent = agent ? 'bot speaking' : (me ? 'listening to you' : 'listening');
    });
    room.on(LivekitClient.RoomEvent.ParticipantConnected, () => { s.textContent = 'bot joined / say something'; });
    room.on(LivekitClient.RoomEvent.Disconnected, () => { s.textContent = 'call ended'; botT = youT = 0; });
    await room.connect(tk.url, tk.token);
    await room.localParticipant.setMicrophoneEnabled(true);
    s.textContent = room.remoteParticipants.size ? 'bot joined / say something' : 'waiting for your bot';
    document.getElementById('end').onclick = () => { room.disconnect(); parent.postMessage('anpit-voice-end', '*'); };
  } catch (e) { s.textContent = 'no voice: ' + e.message; }
})();
</script></body></html>"""


@app.get("/voice", response_class=HTMLResponse)
def voice():
    return VOICE_PAGE


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=4100, log_level="warning")
