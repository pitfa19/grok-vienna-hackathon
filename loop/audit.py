#!/usr/bin/env python3
"""Audit agent: the event log becomes one proposed spec and a director approval.

Requires: openai, python-dotenv, pyyaml
Run from the repo root:

    python loop/audit.py

or, with the voice project supplying the deps:

    cd voice && uv run --with openai python ../loop/audit.py

Reads vault/brokerage/log/events.jsonl, asks Grok for the single most important
repeated process (never a judgement of a person), and writes:

    vault/brokerage/specs/spec-<tool>.md
    vault/brokerage/approvals/appr-spec-<tool>.md

plus two events (spec_created, approval_requested). Reruns overwrite those files
and do not duplicate the log lines.

If the log has a tool_exception for a tool whose spec is already shipped, that
path wins: the spec version bumps, the failing input becomes an eval case,
status goes back to proposed, and a new spec-delta approval is filed.
"""

from __future__ import annotations

import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

import yaml
from dotenv import load_dotenv
from openai import OpenAI

ROOT = Path(__file__).resolve().parent.parent
VAULT = ROOT / "vault" / "brokerage"
LOG_PATH = VAULT / "log" / "events.jsonl"
MODEL = "grok-4.7"

# Channel rules from company/rules.md, kept here so the prompt stays on public facts.
# private-notes.md is never read and never sent.
PUBLIC_RULES = """
Listing copy is one fact sheet published three ways:
- Njuškalo: max 300 characters, facts first.
- Crozilla: max 600 characters, English, includes price per m².
- Website: 120–200 words, narrative.
Every fact must come from the listing. No invented amenities. No private notes.
Public files a tool may use: company/listings.xml, company/rules.md, company/overview.md.
Never use company/private-notes.md.
If the repeated chore is rewriting a listing's description by hand for those channels,
the tool name must be listing-copy.
""".strip()


def say(line: str) -> None:
    print(f"audit: {line}", flush=True)


def now() -> str:
    return datetime.now().strftime("%Y-%m-%dT%H:%M:%S")


def kebab(name: str) -> str:
    text = name.strip().lower().replace("_", "-")
    text = re.sub(r"[^a-z0-9-]+", "-", text).strip("-")
    return text[:48] or "untitled-tool"


def scrub(message: str) -> str:
    key = os.environ.get("XAI_API_KEY") or ""
    if key and key in message:
        return message.replace(key, "***")
    return message


def read_note(path: Path) -> tuple[dict, str]:
    raw = path.read_text()
    if raw.startswith("---"):
        parts = raw.split("---", 2)
        if len(parts) == 3:
            return yaml.safe_load(parts[1]) or {}, parts[2].strip()
    return {}, raw.strip()


def write_note(path: Path, fm: dict, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    dumped = yaml.safe_dump(fm, sort_keys=False, allow_unicode=True)
    path.write_text("---\n" + dumped + "---\n" + body.strip() + "\n")


def read_events() -> list[dict]:
    if not LOG_PATH.exists():
        return []
    events = []
    for lineno, line in enumerate(LOG_PATH.read_text().splitlines(), start=1):
        line = line.strip()
        if not line:
            continue
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            say(f"skipped unreadable log line {lineno}")
    return events


def append_event(type_: str, ref: str, text: str, data: dict | None = None) -> None:
    """Append one audit event unless the same type, ref and version are already logged."""
    data = data or {}
    version = data.get("version")
    if LOG_PATH.exists():
        for line in LOG_PATH.read_text().splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                existing = json.loads(line)
            except json.JSONDecodeError:
                continue
            if (
                existing.get("actor") == "audit"
                and existing.get("type") == type_
                and existing.get("ref") == ref
                and (existing.get("data") or {}).get("version") == version
            ):
                say(f"log already has {type_} for {ref}")
                return
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "ts": now(),
        "actor": "audit",
        "human": None,
        "type": type_,
        "ref": ref,
        "text": text[:120],
        "data": data,
    }
    with LOG_PATH.open("a") as handle:
        handle.write(json.dumps(payload, ensure_ascii=False) + "\n")
    say(f"logged {type_}: {payload['text']}")


def tool_of(event: dict) -> str | None:
    data = event.get("data") if isinstance(event.get("data"), dict) else {}
    if data.get("tool"):
        return kebab(str(data["tool"]))
    actor = str(event.get("actor") or "")
    if actor.startswith("tool:"):
        return kebab(actor.split(":", 1)[1])
    ref = str(event.get("ref") or "")
    match = re.search(r"tools/([a-z0-9-]+)", ref)
    if match:
        return match.group(1)
    match = re.search(r"spec-([a-z0-9-]+)", ref)
    if match:
        return match.group(1)
    return None


def failing_input(event: dict) -> dict:
    data = event.get("data") if isinstance(event.get("data"), dict) else {}
    if isinstance(data.get("input"), dict):
        return data["input"]
    if "input" in data:
        return {"value": data["input"]}
    leftover = {key: value for key, value in data.items() if key != "tool"}
    return leftover or {"text": event.get("text")}


def evidence_marker(event: dict) -> str:
    return f"{event.get('ts')} {event.get('ref')}".strip()


def spec_path(tool: str) -> Path:
    return VAULT / "specs" / f"spec-{tool}.md"


def apply_spec_deltas(events: list[dict]) -> bool:
    """Bump shipped specs that have a new tool_exception. Return True if that was the whole job."""
    saw_relevant = False
    for event in events:
        if event.get("type") != "tool_exception":
            continue
        tool = tool_of(event)
        if not tool:
            say("tool_exception has no tool name; skipped")
            continue
        path = spec_path(tool)
        if not path.exists():
            say(f"tool_exception for {tool}, but specs/spec-{tool}.md does not exist yet")
            continue
        fm, body = read_note(path)
        marker = evidence_marker(event)
        evidence = fm.get("evidence") or []
        if isinstance(evidence, str):
            evidence = [evidence]
        evidence = [str(item) for item in evidence]
        if any(str(event.get("ts")) in item for item in evidence):
            say(f"spec delta for {tool} already includes {event.get('ts')}; files left as they are")
            saw_relevant = True
            continue
        if str(fm.get("status")) != "shipped":
            say(f"tool_exception for {tool}, spec status is {fm.get('status')}; not a shipped spec, so no bump")
            continue
        saw_relevant = True
        try:
            version = int(fm.get("version") or 1) + 1
        except (TypeError, ValueError):
            version = 2
        case_input = failing_input(event)
        expect = {"ok": True}
        data = event.get("data") if isinstance(event.get("data"), dict) else {}
        if isinstance(data.get("expect"), dict):
            expect = data["expect"]
        case = {"input": case_input, "expect": expect}
        fm["status"] = "proposed"
        fm["version"] = version
        fm["approved_by"] = None
        fm["evidence"] = evidence + [marker]
        block = (
            f"\n\n**spec delta (v{version})** — failing input from {marker}\n"
            "```json\n"
            + json.dumps(case, ensure_ascii=False, indent=2)
            + "\n```"
        )
        if "## Eval cases" not in body:
            body = body.rstrip() + "\n\n## Eval cases"
        body = body.rstrip() + block
        write_note(path, fm, body)
        say(f"bumped specs/spec-{tool}.md to v{version} (proposed) and added the failing input as an eval case")

        approval_id = f"appr-spec-{tool}-v{version}"
        sentence = (
            f"Approve a spec delta for {tool}: version {version} adds the input that raised "
            f"a tool_exception as a new eval case."
        )
        write_note(
            VAULT / "approvals" / f"{approval_id}.md",
            {
                "id": approval_id,
                "kind": "spec",
                "ref": f"specs/spec-{tool}",
                "asked_by": "audit",
                "owner": "director",
                "status": "pending",
                "decided_by": None,
            },
            sentence,
        )
        say(f"wrote approvals/{approval_id}.md (spec delta, pending)")
        say(f"sentence: {sentence}")
        ref = f"specs/spec-{tool}"
        append_event(
            "spec_updated",
            ref,
            f"Spec {tool} v{version} adds the input that raised a tool_exception",
            {"version": version, "tool": tool},
        )
        append_event(
            "approval_requested",
            f"approvals/{approval_id}",
            f"Asked the director to approve spec delta {tool} v{version}",
            {"version": version, "tool": tool, "kind": "spec"},
        )
    return saw_relevant


def parse_json(content: str) -> dict:
    text = content.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
    parsed = json.loads(text)
    if not isinstance(parsed, dict):
        raise ValueError("model JSON was not an object")
    return parsed


def ask_grok(events: list[dict]) -> dict:
    key = (os.environ.get("XAI_API_KEY") or "").strip()
    if not key:
        raise SystemExit("audit: XAI_API_KEY is missing from the repo-root .env")
    client = OpenAI(api_key=key, base_url="https://api.x.ai/v1", timeout=90)
    public = [
        {key: event.get(key) for key in ("ts", "actor", "type", "ref", "text", "data")}
        for event in events
    ]
    messages = [
        {
            "role": "system",
            "content": (
                "You audit an office event log and propose one small tool. "
                "Write about a process that keeps breaking or a chore people repeat by hand. "
                "Never rate, rank, or blame a person. Return one JSON object and nothing else."
            ),
        },
        {
            "role": "user",
            "content": (
                "Pick the single most important finding.\n\n"
                "JSON keys:\n"
                '- "tool": kebab-case name\n'
                '- "problem": one short paragraph about the process\n'
                '- "frequency": a short phrase with a count, grounded in the events\n'
                '- "evidence": array of strings copied as "<ts> <ref>" from the events\n'
                '- "what_it_does": what the tool should do\n'
                '- "data_it_may_use": array of public vault paths\n'
                '- "eval_cases": 3 to 6 objects {"name", "input", "expect"}\n'
                '- "approval_sentence": ONE plain sentence, no markdown, starting with '
                '"Approve a spec for a tool that", naming the chore and how often it was done by hand\n\n'
                f"Public rules:\n{PUBLIC_RULES}\n\n"
                f"Events:\n{json.dumps(public, ensure_ascii=False)}"
            ),
        },
    ]
    last_error = "no response"
    for attempt in (1, 2):
        say(f"asking {MODEL} for the most important repeated process (attempt {attempt})")
        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                response_format={"type": "json_object"},
                temperature=0,
            )
            content = response.choices[0].message.content or ""
            return parse_json(content)
        except Exception as exc:  # noqa: BLE001 - one retry, then a clean exit
            last_error = scrub(str(exc))
            say(f"model call failed: {last_error}")
    raise SystemExit(f"audit: could not get a JSON finding from {MODEL}: {last_error}")


def as_list(value) -> list:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def grounded_evidence(raw, events: list[dict]) -> list[str]:
    timestamps = {str(event.get("ts")) for event in events if event.get("ts")}
    found = []
    for item in as_list(raw):
        if isinstance(item, dict):
            text = f"{item.get('ts', '')} {item.get('ref', '')}".strip()
        else:
            text = str(item).strip()
        if any(ts in text for ts in timestamps):
            found.append(text)
    if found:
        return found
    fallback = []
    for event in events:
        data = event.get("data") if isinstance(event.get("data"), dict) else {}
        step = str(data.get("step") or "")
        text = str(event.get("text") or "").lower()
        if step in {"manual_listing_copy", "adhoc_agent_run"} or "by hand" in text or "rewrote" in text:
            fallback.append(evidence_marker(event))
    return fallback


def normalise_cases(raw) -> list[dict]:
    cases = []
    for item in as_list(raw)[:6]:
        if isinstance(item, str):
            cases.append({"name": item, "input": {}, "expect": {}})
            continue
        if not isinstance(item, dict):
            continue
        model_input = item.get("input")
        expect = item.get("expect")
        cases.append(
            {
                "name": str(item.get("name") or item.get("title") or f"case-{len(cases) + 1}"),
                "input": model_input if isinstance(model_input, dict) else {"value": model_input},
                "expect": expect if isinstance(expect, dict) else {"value": expect},
            }
        )
    return cases


def one_sentence(text: str, tool: str, frequency: str) -> str:
    sentence = " ".join(str(text or "").split())
    if sentence and sentence.lower().startswith("approve"):
        return sentence
    how_often = frequency or "several times"
    if tool == "listing-copy":
        return (
            "Approve a spec for a tool that writes listing copy for all three portals from one fact sheet; "
            f"the office rewrote copy by hand {how_often}."
        )
    return f"Approve a spec for a tool that {tool.replace('-', ' ')}; the office repeated that chore {how_often}."


def write_proposal(finding: dict, events: list[dict]) -> None:
    tool = kebab(str(finding.get("tool") or ""))
    problem = " ".join(str(finding.get("problem") or "").split())
    blob = (problem + " " + str(finding.get("what_it_does") or "")).lower()
    if tool != "listing-copy" and "listing" in blob and any(word in blob for word in ("copy", "description", "portal", "channel")):
        say(f"renamed tool {tool} to listing-copy so it matches the listing-copy chore")
        tool = "listing-copy"
    frequency = " ".join(str(finding.get("frequency") or "").split())
    evidence = grounded_evidence(finding.get("evidence"), events)
    what = str(finding.get("what_it_does") or "").strip() or "Turn the repeated chore into one tool with a fixed input and a checked output."
    data_paths = [str(item).strip() for item in as_list(finding.get("data_it_may_use")) if str(item).strip()]
    data_paths = [item for item in data_paths if "private-notes" not in item]
    if not data_paths:
        data_paths = ["company/listings.xml", "company/rules.md"]
    cases = normalise_cases(finding.get("eval_cases"))
    sentence = one_sentence(str(finding.get("approval_sentence") or ""), tool, frequency)

    case_blocks = []
    for index, case in enumerate(cases, start=1):
        case_blocks.append(
            f"{index}. **{case['name']}**\n```json\n"
            + json.dumps({"input": case["input"], "expect": case["expect"]}, ensure_ascii=False, indent=2)
            + "\n```"
        )
    data_lines = "\n".join(f"- `{path}`" for path in data_paths)
    frequency_line = f"\n\nHow often: {frequency}" if frequency else ""
    body = (
        f"## Problem\n{problem or 'A chore in the log is still done by hand.'}{frequency_line}\n\n"
        f"## What the tool does\n{what}\n\n"
        f"## Data it may use\n{data_lines}\n\n"
        f"## Eval cases\n" + ("\n\n".join(case_blocks) if case_blocks else "None returned.")
    )
    spec_id = f"spec-{tool}"
    write_note(
        spec_path(tool),
        {
            "id": spec_id,
            "status": "proposed",
            "source": "audit",
            "evidence": evidence,
            "tool": tool,
            "version": 1,
            "approved_by": None,
        },
        body,
    )
    say(f"wrote specs/{spec_id}.md (proposed, v1, {len(evidence)} evidence refs, {len(cases)} eval cases)")

    approval_id = f"appr-{spec_id}"
    write_note(
        VAULT / "approvals" / f"{approval_id}.md",
        {
            "id": approval_id,
            "kind": "spec",
            "ref": f"specs/{spec_id}",
            "asked_by": "audit",
            "owner": "director",
            "status": "pending",
            "decided_by": None,
        },
        sentence,
    )
    say(f"wrote approvals/{approval_id}.md (pending, owner director)")
    say(f"sentence: {sentence}")

    append_event(
        "spec_created",
        f"specs/{spec_id}",
        f"Proposed spec {tool}: {frequency or 'repeated manual work'}"[:120],
        {"version": 1, "tool": tool},
    )
    append_event(
        "approval_requested",
        f"approvals/{approval_id}",
        f"Asked the director to approve spec {tool}",
        {"version": 1, "tool": tool, "kind": "spec"},
    )


def main() -> None:
    load_dotenv(ROOT / ".env")
    os.chdir(ROOT)
    events = read_events()
    hand = 0
    for event in events:
        data = event.get("data") if isinstance(event.get("data"), dict) else {}
        text = str(event.get("text") or "").lower()
        if data.get("step") in {"manual_listing_copy", "adhoc_agent_run"} or "by hand" in text:
            hand += 1
    say(f"read {len(events)} events from vault/brokerage/log/events.jsonl ({hand} are work done by hand)")
    if not events:
        raise SystemExit("audit: event log is empty")
    if apply_spec_deltas(events):
        say("done (spec delta)")
        return
    finding = ask_grok(events)
    tool = kebab(str(finding.get("tool") or "finding"))
    frequency = " ".join(str(finding.get("frequency") or "").split())
    say(f"finding: {tool}" + (f" — {frequency}" if frequency else ""))
    write_proposal(finding, events)
    say("done")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as exc:  # noqa: BLE001 - last-resort trace for the demo
        print(f"audit: failed: {scrub(str(exc))}", file=sys.stderr)
        raise SystemExit(1) from exc
