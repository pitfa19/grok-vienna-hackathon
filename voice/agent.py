"""Percept-1 voice front door: the director talks, the vault changes.

Run:  cd voice && uv run agent.py dev
Then open https://agents-playground.livekit.io (or the LiveKit Agent Console), connect to the
same LiveKit project, and talk. English only (Percept-1 beta).

The agent only writes files in vault/brokerage/ (see contracts/README.md). Long work is done by other
agents that read those files; every tool here returns in well under Percept-1's 55 s limit.
"""

from __future__ import annotations

import asyncio
import json
import logging
import re
from datetime import datetime
from pathlib import Path

import yaml
from dotenv import load_dotenv
from livekit import rtc
from livekit.agents import Agent, AgentServer, AgentSession, JobContext, ToolError, cli, function_tool
from livekit.plugins import mazed

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

VAULT = ROOT / "vault" / "brokerage"
DIRECTOR = "director"
TEAM = {"ana": "Ana", "marko": "Marko", "ivana": "Ivana"}  # estate agents (synthetic)

log = logging.getLogger("voice")


# ---------- vault helpers (tiny; lane B will replace with contracts/vault.py) ----------

def now() -> str:
    return datetime.now().strftime("%Y-%m-%dT%H:%M:%S")


def event(actor: str, type_: str, ref: str, text: str, human: str = DIRECTOR, data: dict | None = None) -> None:
    (VAULT / "log").mkdir(parents=True, exist_ok=True)
    line = {"ts": now(), "actor": actor, "human": human, "type": type_, "ref": ref, "text": text[:120],
            "data": data or {}}
    with open(VAULT / "log" / "events.jsonl", "a") as f:
        f.write(json.dumps(line, ensure_ascii=False) + "\n")


def read_note(path: Path) -> tuple[dict, str]:
    raw = path.read_text()
    if raw.startswith("---"):
        _, fm, body = raw.split("---", 2)
        return yaml.safe_load(fm) or {}, body.strip()
    return {}, raw


def write_note(path: Path, fm: dict, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text("---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True) + "---\n" + body.strip() + "\n")
    tmp.replace(path)


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:40]


# ---------- tools the director can use by voice ----------

@function_tool
async def assign_enquiry(person: str, enquiry: str) -> str:
    """Assign a buyer enquiry to one estate agent. Their bot adds it to their to-do list and notifies them.

    Args:
        person: first name of the estate agent, e.g. "Ana"
        enquiry: short description of the enquiry in the director's words, e.g. "Split apartment, budget 250k"
    """
    key = person.strip().lower()
    if key not in TEAM:
        raise ToolError(f"There is no estate agent called {person}. The team is {', '.join(TEAM.values())}.")
    task_id = f"enq-{datetime.now():%H%M%S}-{slug(enquiry)}"
    write_note(VAULT / "tasks" / f"{task_id}.md",
               {"id": task_id, "title": enquiry, "status": "todo", "owner": key, "assigned_by": DIRECTOR,
                "created": now()},
               f"Assigned by the director by voice.\n\n> {enquiry}\n\n## Result\n")
    event(f"human:{DIRECTOR}", "task_created", f"tasks/{task_id}", f"Director assigned '{enquiry}' to {TEAM[key]}")
    event(f"bot:{key}", "message", f"tasks/{task_id}", f"{TEAM[key]}'s bot added it to the to-do list and notified {TEAM[key]}",
          human=key)
    return f"Done. {TEAM[key]} has it on her list and was notified. Task id {task_id}."


@function_tool
async def team_status() -> str:
    """What is the team working on right now? Lists open tasks and the latest agent activity."""
    tasks = []
    for p in sorted((VAULT / "tasks").glob("*.md")):
        fm, _ = read_note(p)
        if fm.get("status") != "done":
            tasks.append(f"{TEAM.get(fm.get('owner'), fm.get('owner'))}: {fm.get('title')} ({fm.get('status')})")
    recent = []
    log_file = VAULT / "log" / "events.jsonl"
    if log_file.exists():
        for line in log_file.read_text().splitlines()[-5:]:
            recent.append(json.loads(line)["text"])
    return json.dumps({"open_tasks": tasks[:10], "latest_activity": recent})


@function_tool
async def pending_approvals() -> str:
    """List the things waiting for the director's decision ("Needs you")."""
    items = []
    for p in sorted((VAULT / "approvals").glob("*.md")):
        fm, body = read_note(p)
        if fm.get("status") == "pending" and fm.get("owner", DIRECTOR) == DIRECTOR:
            items.append({"id": fm.get("id", p.stem), "kind": fm.get("kind"), "what": body.splitlines()[0] if body else ""})
    return json.dumps(items) if items else "Nothing is waiting for you."


@function_tool
async def decide_approval(approve: bool, approval_id: str = "") -> str:
    """Record the director's spoken decision on a pending item. Only call this after the director clearly said yes or no.

    Args:
        approve: true if the director approved, false if they rejected
        approval_id: id of the pending item as given by pending_approvals or your announcement.
            Leave empty to decide the most recently announced pending item. Never guess an id.
    """
    if not approval_id:
        pending = [p for p in (VAULT / "approvals").glob("*.md") if read_note(p)[0].get("status") == "pending"]
        if not pending:
            raise ToolError("Nothing is pending.")
        approval_id = max(pending, key=lambda p: p.stat().st_mtime).stem
    path = VAULT / "approvals" / f"{approval_id}.md"
    if not path.exists():
        raise ToolError(f"No pending item called {approval_id}.")
    fm, body = read_note(path)
    if fm.get("status") != "pending":
        raise ToolError(f"{approval_id} was already {fm.get('status')} by {fm.get('decided_by')}.")
    fm["status"] = "approved" if approve else "rejected"
    fm["decided_by"] = DIRECTOR
    fm["decided_at"] = now()
    write_note(path, fm, body)
    event(f"human:{DIRECTOR}", "approval_decided", f"approvals/{approval_id}",
          f"Director {fm['status']} {approval_id} by voice", data={"ref": fm.get("ref")})
    return f"Recorded: {approval_id} {fm['status']} by the director."


INSTRUCTIONS = f"""You are Vera, the voice assistant of the director of a small real-estate brokerage on the
Croatian coast. The director runs the office; the estate agents are {', '.join(TEAM.values())}. Each person has
their own AI bot, and every human stays responsible for their bot's work.

What you do:
- When the director hands out a buyer enquiry ("give the Split enquiry to Ana"), call assign_enquiry.
- When asked what the team is doing, call team_status and summarise in one or two sentences.
- When asked what needs their attention, call pending_approvals.
- When you announce a pending item and the director clearly says yes or no, call decide_approval.
  Never approve or reject anything the director did not clearly decide. If unsure, ask.

Keep every reply short and spoken-style: one or two sentences. Never read out ids unless asked."""

server = AgentServer()


async def watch_approvals(session: AgentSession, stop: asyncio.Event) -> None:
    """Speak up when a new item lands in "Needs you" (the feedback loop's voice moment)."""
    seen = {p.stem for p in (VAULT / "approvals").glob("*.md")}
    while not stop.is_set():
        await asyncio.sleep(2)
        for p in sorted((VAULT / "approvals").glob("*.md")):
            if p.stem in seen:
                continue
            seen.add(p.stem)
            fm, body = read_note(p)
            if fm.get("status") != "pending":
                continue
            what = body.splitlines()[0] if body else fm.get("ref", "")
            log.info("announcing %s", p.stem)
            try:
                await session.generate_reply(
                    instructions=f"Interrupt politely and tell the director, in one or two sentences, that "
                                 f"{fm.get('asked_by', 'an agent')} needs a decision (item {p.stem}): {what} "
                                 f"Then ask whether they approve.")
            except Exception as e:  # noqa: BLE001 - keep watching even if one announcement fails
                log.warning("announce failed: %s", e)


@server.rtc_session()
async def entrypoint(ctx: JobContext):
    await ctx.connect()
    (VAULT / "approvals").mkdir(parents=True, exist_ok=True)
    session = AgentSession(llm=mazed.realtime.RealtimeModel(
        voice="sophie", keyterms=list(TEAM.values()) + ["Split", "Makarska", "Zadar", "Hvar", "enquiry"]))

    @session.on("error")
    def _on_error(ev):
        log.error("session error: %s", ev.error)

    await session.start(
        agent=Agent(instructions=INSTRUCTIONS,
                    tools=[assign_enquiry, team_status, pending_approvals, decide_approval]),
        room=ctx.room)
    event("bot:director", "message", "voice", "Director's voice assistant joined")
    # Greet only once the director's microphone is live, otherwise the greeting plays into nothing.
    participant = await ctx.wait_for_participant()
    for _ in range(60):  # up to ~30 s
        if any(pub.source == rtc.TrackSource.SOURCE_MICROPHONE for pub in participant.track_publications.values()):
            break
        await asyncio.sleep(0.5)
    await asyncio.sleep(1.0)
    await session.generate_reply(instructions="Greet the director in one short sentence as Vera and ask what they need.")

    stop = asyncio.Event()
    async def _stop():
        stop.set()

    ctx.add_shutdown_callback(_stop)
    await watch_approvals(session, stop)


if __name__ == "__main__":
    cli.run_app(server)
