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
 html,body{margin:0;height:100%;background:#0b0b0c;color:#f4f4f5;font:14px -apple-system,Inter,sans-serif}
 .box{height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;text-align:center;padding:0 24px}
 .orb{width:96px;height:96px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#6ee7b7,#059669);transition:transform .08s;box-shadow:0 0 40px #05966955}
 .orb.idle{background:radial-gradient(circle at 35% 30%,#a1a1aa,#3f3f46);box-shadow:none}
 #s{color:#a1a1aa} button{background:#27272a;color:#f4f4f5;border:1px solid #3f3f46;border-radius:999px;padding:8px 18px;font:inherit;cursor:pointer}
 small{color:#71717a}
</style></head><body><div class="box">
 <div class="orb idle" id="orb"></div>
 <div><b id="who"></b><div id="s">Connecting…</div></div>
 <button id="end">End call</button>
 <small>Voice by Mazed Percept-1. What you say goes to your own bot.</small>
</div>
<script src="https://cdn.jsdelivr.net/npm/livekit-client@2/dist/livekit-client.umd.min.js"></script>
<script>
(async () => {
  const person = new URLSearchParams(location.search).get('person') || 'ivan';
  const s = document.getElementById('s'), orb = document.getElementById('orb');
  document.getElementById('who').textContent = person[0].toUpperCase() + person.slice(1) + "'s bot";
  try {
    const t = await (await fetch('voice-token?person=' + person)).json();
    const room = new LivekitClient.Room();
    room.on(LivekitClient.RoomEvent.TrackSubscribed, (track) => { if (track.kind === 'audio') document.body.appendChild(track.attach()); });
    room.on(LivekitClient.RoomEvent.ActiveSpeakersChanged, (sp) => {
      const agent = sp.find(p => !p.isLocal); orb.style.transform = 'scale(' + (1 + (agent ? agent.audioLevel : 0) * 0.6) + ')';
      s.textContent = agent ? 'Speaking…' : (sp.length ? 'Listening to you…' : 'Listening…');
    });
    room.on(LivekitClient.RoomEvent.ParticipantConnected, () => { s.textContent = 'Your bot joined. Say something.'; orb.classList.remove('idle'); });
    room.on(LivekitClient.RoomEvent.Disconnected, () => { s.textContent = 'Call ended.'; orb.classList.add('idle'); });
    await room.connect(t.url, t.token);
    await room.localParticipant.setMicrophoneEnabled(true);
    s.textContent = 'Waiting for your bot to join…';
    if (room.remoteParticipants.size) { s.textContent = 'Your bot joined. Say something.'; orb.classList.remove('idle'); }
    document.getElementById('end').onclick = () => { room.disconnect(); parent.postMessage('anpit-voice-end', '*'); };
  } catch (e) { s.textContent = 'Could not start voice: ' + e.message; }
})();
</script></body></html>"""


@app.get("/voice", response_class=HTMLResponse)
def voice():
    return VOICE_PAGE


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=4100, log_level="warning")
