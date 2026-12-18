"""Self-test of the voice loop without a human: a fake director joins, a pending approval appears,
Vera should announce it, the fake director says "yes" (macOS `say`), and the approval must end up
approved by the director.

Run (with `uv run agent.py dev` running in another terminal):  cd voice && uv run selftest.py
"""

import asyncio
import os
import subprocess
import tempfile
import time
import wave
from datetime import datetime
from pathlib import Path

import yaml
from dotenv import load_dotenv
from livekit import api, rtc

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")
APPROVALS = ROOT / "vault" / "brokerage" / "approvals"
SR = 48000


def tts(text: str) -> list[bytes]:
    path = Path(tempfile.mkdtemp()) / "say.wav"
    subprocess.run(["say", "-o", str(path), "--file-format=WAVE", f"--data-format=LEI16@{SR}", text], check=True)
    with wave.open(str(path)) as w:
        assert w.getnchannels() == 1 and w.getframerate() == SR
        data = w.readframes(w.getnframes())
    step = SR // 100 * 2  # 10 ms of 16-bit mono
    return [data[i:i + step].ljust(step, b"\0") for i in range(0, len(data), step)]


async def play(source: rtc.AudioSource, chunks: list[bytes]) -> None:
    for c in chunks:
        await source.capture_frame(rtc.AudioFrame(c, SR, 1, len(c) // 2))


async def silence(source: rtc.AudioSource, seconds: float) -> None:
    await play(source, [b"\0" * (SR // 100 * 2)] * int(seconds * 100))


async def main() -> None:
    room_name = f"selftest-{int(time.time())}"
    token = (api.AccessToken(os.environ["LIVEKIT_API_KEY"], os.environ["LIVEKIT_API_SECRET"])
             .with_identity("director").with_name("Director")
             .with_grants(api.VideoGrants(room_join=True, room=room_name)).to_jwt())
    room = rtc.Room()
    heard: list[str] = []

    @room.on("transcription_received")
    def _t(segments, participant, publication):
        for s in segments:
            if s.final:
                heard.append(s.text)
                print("VERA:", s.text)

    await room.connect(os.environ["LIVEKIT_URL"], token)
    source = rtc.AudioSource(SR, 1)
    track = rtc.LocalAudioTrack.create_audio_track("mic", source)
    await room.local_participant.publish_track(track, rtc.TrackPublishOptions(source=rtc.TrackSource.SOURCE_MICROPHONE))
    print("joined", room_name)

    await silence(source, 12)  # agent joins, Percept-1 starts, Vera greets

    appr_id = f"appr-selftest-{datetime.now():%H%M%S}"
    APPROVALS.mkdir(parents=True, exist_ok=True)
    fm = {"id": appr_id, "kind": "ship", "ref": "specs/spec-listing-copy", "asked_by": "the audit agent",
          "owner": "director", "status": "pending", "decided_by": None}
    (APPROVALS / f"{appr_id}.md").write_text(
        "---\n" + yaml.safe_dump(fm, sort_keys=False) + "---\n"
        "Ship version 2 of the listing-copy tool: it crashed on 2 listings without a price; the fix passes all 6 eval cases.\n")
    print("created", appr_id)

    await silence(source, 14)  # Vera announces it
    await play(source, tts("Yes, I approve it."))
    print("said yes")

    for _ in range(30):
        await silence(source, 1)
        fm2 = yaml.safe_load((APPROVALS / f"{appr_id}.md").read_text().split("---")[1])
        if fm2.get("status") != "pending":
            break
    print("RESULT:", appr_id, "status=", fm2.get("status"), "decided_by=", fm2.get("decided_by"))
    await room.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
