"""Percept-1 voice for anpit intelligence: you talk, your own bot acts.

The voice agent does no work itself. Everything the person says goes to their bot's one chat in their
anpit intelligence instance (a T3 Code thread), and the bot's answer is spoken back. When a colleague's
bot sends something while you are on the call, the voice agent speaks up.

Run:  cd voice && uv run anpit_voice.py dev
The mic button in the app opens a call in a room named anpit-<person>-<id>, and this worker joins it.
Needs MAZED_API_KEY, LIVEKIT_URL, LIVEKIT_API_KEY and LIVEKIT_API_SECRET in ../.env, and the instances
from anpit-intelligence/anpit/setup.sh running on this machine.
"""

from __future__ import annotations

import asyncio
import json
import logging
import os
from pathlib import Path

from dotenv import load_dotenv
from livekit import rtc
from livekit.agents import Agent, AgentServer, AgentSession, JobContext, ToolError, cli, function_tool
from livekit.plugins import mazed

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

DEFAULT_PERSON = os.environ.get("ANPIT_PERSON", "ivan").lower()
PEOPLE = json.loads((Path(os.environ.get("ANPIT_HOME", Path.home() / ".anpit")) / "people.json").read_text())["people"]
T3 = os.environ.get("T3BIN", "t3").split()
TOOL_LIMIT_S = 50  # Percept-1 gives a tool 55 s

log = logging.getLogger("anpit-voice")
spoken_by_tool: set[str] = set()  # bot replies the voice agent already carried, so the watcher skips them


async def t3(*args: str, text: str | None = None, timeout: float = TOOL_LIMIT_S) -> str:
    proc = await asyncio.create_subprocess_exec(
        *T3, *args, stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
    out, err = await asyncio.wait_for(proc.communicate(text.encode() if text else None), timeout)
    if proc.returncode not in (0, None):
        raise RuntimeError(err.decode()[-300:] or out.decode()[-300:])
    return out.decode()


def person_of(room_name: str) -> dict:
    """Rooms are named anpit-<person>-<id>, so one worker serves every person's bot."""
    parts = room_name.split("-")
    key = parts[1] if len(parts) > 2 and parts[0] == "anpit" and parts[1] in PEOPLE else DEFAULT_PERSON
    return PEOPLE[key]


def tools_for(me: dict):
    @function_tool
    async def tell_my_bot(message: str) -> str:
        """Pass what the person said to their own bot and return the bot's answer.

        Use it for every request: handing work to a colleague, asking what is on the to-do list, answering a
        task, asking for an audit. Pass the person's words in full, do not shorten or reinterpret them.
        """
        try:
            raw = await t3("thread", "send", "--base-dir", me["home"], "--wait", "--json", me["thread"], "-", text=message)
        except asyncio.TimeoutError:
            return "The bot is still working on it. Tell the person it will report in the chat when it is done."
        except RuntimeError as e:
            raise ToolError(f"The bot could not be reached: {e}") from e
        reply = (json.loads(raw[raw.index("{"):]).get("reply") or "").strip()
        spoken_by_tool.add(reply)
        return reply or "The bot gave no answer."

    return [tell_my_bot]


async def last_bot_message(me: dict) -> str:
    raw = await t3("thread", "show", "--base-dir", me["home"], "--json", "--messages", "1", me["thread"], timeout=20)
    messages = json.loads(raw[raw.index("{"):]).get("messages") or []
    last = messages[-1] if messages else {}
    return (last.get("text") or "").strip() if last.get("role") == "assistant" else ""


async def watch_bot(session: AgentSession, stop: asyncio.Event, me: dict) -> None:
    """Speak up when the bot says something the person did not ask for by voice, such as a colleague's task."""
    seen = await last_bot_message(me)
    while not stop.is_set():
        await asyncio.sleep(3)
        try:
            text = await last_bot_message(me)
        except Exception as e:  # noqa: BLE001 - keep watching if one read fails
            log.warning("watch failed: %s", e)
            continue
        if not text or text == seen:
            continue
        seen = text
        if text in spoken_by_tool:
            continue
        await session.generate_reply(
            instructions=f"Interrupt politely and tell {me['name']}, in one or two sentences, what their bot just reported: {text[:900]}")


def instructions_for(me: dict) -> str:
    return f"""You are the voice of {me['name']}'s work bot at a small real estate brokerage. {me['name']} is the {me['role']}.
You do nothing yourself. For every request call tell_my_bot with {me['name']}'s own words, then say the bot's
answer in one or two spoken sentences. Never invent an answer and never read out file names or ids unless asked."""


server = AgentServer()


@server.rtc_session()
async def entrypoint(ctx: JobContext):
    await ctx.connect()
    session = AgentSession(llm=mazed.realtime.RealtimeModel(
        voice="sophie", keyterms=[p["name"] for p in PEOPLE.values()] + ["Zadar", "enquiry", "Novak", "Horvat", "audit"]))

    @session.on("error")
    def _on_error(ev):
        log.error("session error: %s", ev.error)

    me = person_of(ctx.room.name)
    await session.start(agent=Agent(instructions=instructions_for(me), tools=tools_for(me)), room=ctx.room)
    # Greet only once the microphone is live, otherwise the greeting plays into nothing.
    participant = await ctx.wait_for_participant()
    for _ in range(60):
        if any(pub.source == rtc.TrackSource.SOURCE_MICROPHONE for pub in participant.track_publications.values()):
            break
        await asyncio.sleep(0.5)
    await asyncio.sleep(1.0)
    await session.generate_reply(instructions=f"Greet {me['name']} in one short sentence and ask what they need.")

    stop = asyncio.Event()

    async def _stop():
        stop.set()

    ctx.add_shutdown_callback(_stop)
    await watch_bot(session, stop, me)


if __name__ == "__main__":
    cli.run_app(server)
