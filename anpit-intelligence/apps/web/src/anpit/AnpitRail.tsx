// anpit intelligence: the slim rail that replaces T3 Code's thread sidebar.
// One instance is one person's bot, so there is no thread list. The rail shows the team instead:
// every person, the machine their bot runs on, and the devices connected to it. The admin also gets
// the specs canvas, and everyone gets voice (Mazed Percept-1) in place of dictation.
import { useEffect, useState } from "react";

import { useVisibleThreadShells } from "../state/entities";

interface Device {
  readonly label: string;
  readonly via: string;
}

interface TeamMember {
  readonly key: string;
  readonly name: string;
  readonly role: string;
  readonly machine: string | null;
  readonly online: boolean;
  readonly devices: ReadonlyArray<Device>;
}

interface Spec {
  readonly id: string;
  readonly title: string;
  readonly body: string;
  readonly written: string;
}

const ADMIN = "ivan";
const POLL_MS = 5_000;

/** The side service (anpit/api.py) answers on port 4100 of the machine that serves this page. */
function api(path: string): string {
  return `${window.location.protocol}//${window.location.hostname}:4100/${path}`;
}

function usePolled<T>(path: string, enabled: boolean, initial: T): T {
  const [value, setValue] = useState<T>(initial);
  useEffect(() => {
    if (!enabled) return;
    let cancelled = false;
    const load = () => {
      void fetch(api(path))
        .then((response) => response.json())
        .then((next: T) => {
          if (!cancelled) setValue(next);
        })
        .catch(() => undefined);
    };
    load();
    const timer = window.setInterval(load, POLL_MS);
    return () => {
      cancelled = true;
      window.clearInterval(timer);
    };
  }, [path, enabled]);
  return value;
}

function SpecsCanvas({ specs, onClose }: { specs: ReadonlyArray<Spec>; onClose: () => void }) {
  const [open, setOpen] = useState<string | null>(null);
  const [auditing, setAuditing] = useState(false);
  const runAudit = () => {
    setAuditing(true);
    void fetch(api("audit"), { method: "POST" }).finally(() => {
      window.setTimeout(() => setAuditing(false), 45_000);
    });
  };
  return (
    <div className="fixed inset-y-0 right-0 z-50 flex w-[min(560px,100vw)] flex-col border-l border-border bg-background shadow-2xl">
      <div className="flex items-center gap-3 border-b border-border px-5 py-4">
        <div className="flex-1">
          <div className="text-base font-semibold">Specs canvas</div>
          <div className="text-muted-foreground text-xs">
            What the audit found in the team's work. Only the admin sees this.
          </div>
        </div>
        <button
          type="button"
          onClick={runAudit}
          disabled={auditing}
          className="rounded-full bg-zinc-100 px-3 py-1.5 text-xs font-medium text-black disabled:opacity-60"
        >
          {auditing ? "Audit running…" : "Run audit"}
        </button>
        <button
          type="button"
          onClick={onClose}
          className="text-muted-foreground rounded-full border border-border px-3 py-1.5 text-xs"
        >
          Close
        </button>
      </div>
      <div className="flex min-h-0 flex-1 flex-col gap-3 overflow-y-auto p-5">
        {specs.length === 0 ? (
          <div className="text-muted-foreground text-sm">No specs yet. Run an audit.</div>
        ) : null}
        {specs.map((spec) => (
          <div key={spec.id} className="rounded-xl border border-border bg-card p-4">
            <button
              type="button"
              className="flex w-full items-start gap-3 text-left"
              onClick={() => setOpen(open === spec.id ? null : spec.id)}
            >
              <span className="mt-1.5 inline-block size-2 shrink-0 rounded-full bg-zinc-300" />
              <span className="flex-1">
                <span className="block text-sm font-medium">{spec.title}</span>
                <span className="text-muted-foreground block text-xs">
                  proposed · written {spec.written}
                </span>
              </span>
              <span className="text-muted-foreground text-xs">
                {open === spec.id ? "Hide" : "Open"}
              </span>
            </button>
            {open === spec.id ? (
              <pre className="text-muted-foreground mt-3 font-sans text-[13px] leading-relaxed whitespace-pre-wrap">
                {spec.body}
              </pre>
            ) : null}
          </div>
        ))}
      </div>
    </div>
  );
}

/** How this browser reaches the instance, named the way T3 Code names routes. */
function routeOfThisDevice(): string {
  const host = window.location.hostname;
  if (host === "localhost" || host === "127.0.0.1") return "SSH";
  if (host.endsWith(".ts.net")) return "Tailscale HTTPS";
  return "Private network";
}

function RouteChip({ label }: { label: string }) {
  return (
    <span className="shrink-0 rounded-full border border-zinc-500 bg-transparent uppercase tracking-wider px-2 py-0.5 text-[10px] leading-4 font-medium whitespace-nowrap text-zinc-200">
      {label}
    </span>
  );
}

function SectionTitle({ title, note }: { title: string; note?: string }) {
  return (
    <div className="flex items-baseline justify-between px-1">
      <span className="text-muted-foreground text-[11px] font-semibold tracking-wider uppercase">
        {title}
      </span>
      {note ? <span className="text-muted-foreground text-[11px]">{note}</span> : null}
    </div>
  );
}

/**
 * The environments map, sized for the rail: this device and its route, the machines that run bots,
 * who lives on each, and every other device signed in. A new device shows up by itself.
 */
function EnvironmentMap({ team, me }: { team: ReadonlyArray<TeamMember>; me: string }) {
  const machines = new Map<string, TeamMember[]>();
  for (const member of team) {
    const name = member.online ? (member.machine ?? "This machine") : "Offline";
    machines.set(name, [...(machines.get(name) ?? []), member]);
  }
  const devices = new Map<string, { via: string; reaches: string[] }>();
  for (const member of team) {
    for (const device of member.devices) {
      const entry = devices.get(device.label) ?? {
        via: device.via === "private network" ? "Tailscale HTTPS" : "SSH",
        reaches: [],
      };
      entry.reaches.push(member.name);
      devices.set(device.label, entry);
    }
  }
  return (
    <div className="flex flex-col gap-6 text-xs">
      <div className="flex flex-col">
        <SectionTitle
          title="Environments"
          note={`${machines.size} ${machines.size === 1 ? "machine" : "machines"}`}
        />
        <div className="mt-3 flex w-fit items-center gap-2 rounded-full border border-border bg-card py-2 pr-4 pl-3">
          <DeviceIcon kind="browser" />
          <span className="text-[13px] font-semibold">This device</span>
        </div>
        {[...machines.entries()].map(([machine, members]) => (
          <div key={machine} className="flex flex-col">
            {/* the route, drawn the way T3 Code draws it: a green line with the route's name on it */}
            <div className="flex h-11 items-center gap-3 pl-[22px]">
              <span className="h-full w-0.5 rounded-full bg-zinc-100" />
              <RouteChip label={routeOfThisDevice()} />
            </div>
            <div className="rounded-2xl border border-border bg-card">
              <div className="flex items-center gap-3 px-3 py-3">
                <span className="relative flex size-9 shrink-0 items-center justify-center rounded-lg bg-zinc-500/15">
                  <DeviceIcon kind="machine" />
                  <span
                    className={`absolute -right-0.5 -bottom-0.5 size-2.5 rounded-full border-2 border-[var(--card)] ${machine === "Offline" ? "bg-zinc-500" : "bg-zinc-100"}`}
                  />
                </span>
                <span className="min-w-0 flex-1">
                  <span className="block truncate text-[13px] leading-tight font-semibold">
                    {machine}
                  </span>
                  <span className="text-muted-foreground block text-[11px] leading-snug">
                    {members.length} {members.length === 1 ? "bot" : "bots"} running
                  </span>
                </span>
              </div>
              <div className="flex flex-col gap-3 border-t border-border px-3 py-3">
                {members.map((member) => (
                  <div key={member.key} className="flex items-center gap-3">
                    <span className="flex size-7 shrink-0 items-center justify-center rounded-full bg-zinc-500/25 text-[11px] font-semibold">
                      {member.name.slice(0, 1)}
                    </span>
                    <span className="min-w-0 flex-1">
                      <span className="block truncate text-[13px] leading-tight font-medium">
                        {member.name}
                      </span>
                      <span className="text-muted-foreground block truncate text-[11px] leading-snug">
                        {member.role}
                      </span>
                    </span>
                    {member.key === me ? (
                      <span className="shrink-0 rounded-full border border-zinc-600 bg-transparent px-2 py-0.5 text-[10px] leading-4 text-zinc-200">
                        you
                      </span>
                    ) : null}
                  </div>
                ))}
              </div>
            </div>
          </div>
        ))}
      </div>

      {devices.size > 0 ? (
        <div className="flex flex-col gap-2">
          <SectionTitle title="Connected devices" note={String(devices.size)} />
          {[...devices.entries()].map(([label, device]) => (
            <div key={label} className="flex items-center gap-3 rounded-2xl border border-border px-3 py-2.5">
              <span className="relative flex size-8 shrink-0 items-center justify-center rounded-lg bg-zinc-500/15">
                <DeviceIcon kind="laptop" />
                <span className="absolute -right-0.5 -bottom-0.5 size-2.5 rounded-full border-2 border-[var(--background)] bg-zinc-100" />
              </span>
              <span className="min-w-0 flex-1">
                <span className="block truncate text-[13px] leading-tight font-medium">{label}</span>
                <span className="text-muted-foreground block truncate text-[11px] leading-snug">
                  {device.via} · {device.reaches.join(", ")}
                </span>
              </span>
            </div>
          ))}
        </div>
      ) : null}
    </div>
  );
}

function DeviceIcon({ kind }: { kind: "browser" | "machine" | "laptop" }) {
  return (
    <svg
      viewBox="0 0 24 24"
      className="size-4"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.8"
      strokeLinecap="round"
      strokeLinejoin="round"
    >
      {kind === "browser" ? (
        <>
          <rect x="3" y="5" width="18" height="14" rx="2" />
          <path d="M3 9h18M6.5 7h.01M9 7h.01" />
        </>
      ) : kind === "machine" ? (
        <>
          <rect x="3" y="7" width="18" height="10" rx="2.5" />
          <path d="M7 12h.01" />
        </>
      ) : (
        <>
          <rect x="5" y="5" width="14" height="10" rx="1.5" />
          <path d="M3 19h18" />
        </>
      )}
    </svg>
  );
}

interface TodoItem {
  readonly done: boolean;
  readonly text: string;
  readonly from: string;
}

/** Right side panel: the person's to-do list. A task a colleague delegates appears here by itself. */
function TodoPanel({ items }: { items: ReadonlyArray<TodoItem> }) {
  const [open, setOpen] = useState(true);
  useEffect(() => {
    document.body.classList.toggle("anpit-todo-open", open);
    return () => document.body.classList.remove("anpit-todo-open");
  }, [open]);
  const openCount = items.filter((item) => !item.done).length;
  if (!open) {
    return (
      <button
        type="button"
        onClick={() => setOpen(true)}
        className="fixed top-3 right-4 z-40 rounded-full border border-border bg-card px-3 py-1.5 text-xs"
      >
        To-do · {openCount}
      </button>
    );
  }
  return (
    <div className="fixed inset-y-0 right-0 z-40 flex w-[300px] flex-col border-l border-border bg-background">
      <div className="flex items-center justify-between px-4 pt-4 pb-3">
        <div className="text-sm font-semibold">
          To-do <span className="text-muted-foreground font-normal">· {openCount} open</span>
        </div>
        <button type="button" onClick={() => setOpen(false)} className="text-muted-foreground text-xs">
          hide
        </button>
      </div>
      <div className="flex min-h-0 flex-1 flex-col gap-2 overflow-y-auto px-3 pb-24">
        {items.length === 0 ? (
          <div className="text-muted-foreground px-1 text-xs">
            Nothing yet. Tasks from colleagues appear here.
          </div>
        ) : null}
        {items.map((item, index) => (
          <div
            // oxlint-disable-next-line react/no-array-index-key -- todo lines have no id of their own
            key={index}
            className={`rounded-lg border border-border p-3 text-xs leading-relaxed ${item.done ? "opacity-50" : "bg-card"}`}
          >
            <div className="flex items-start gap-2">
              <span
                className={`mt-0.5 inline-flex size-3.5 shrink-0 items-center justify-center rounded border ${item.done ? "border-zinc-100 bg-zinc-100 text-black" : "border-zinc-500"}`}
              >
                {item.done ? "✓" : ""}
              </span>
              <span className={item.done ? "line-through" : ""}>
                {item.text.length > 220 ? `${item.text.slice(0, 220)}…` : item.text}
              </span>
            </div>
            {item.from ? (
              <div className="mt-1.5 pl-5 text-[11px] text-zinc-300">from {item.from}</div>
            ) : null}
          </div>
        ))}
      </div>
    </div>
  );
}

function VoiceCall({ person, onClose }: { person: string; onClose: () => void }) {
  useEffect(() => {
    const onMessage = (event: MessageEvent) => {
      if (event.data === "anpit-voice-end") onClose();
    };
    window.addEventListener("message", onMessage);
    return () => window.removeEventListener("message", onMessage);
  }, [onClose]);
  return (
    <div className="h-64 shrink-0 overflow-hidden rounded-xl border border-border">
      <iframe
        title="Voice"
        src={api(`voice?person=${person}`)}
        allow="microphone; autoplay"
        className="size-full border-0"
      />
    </div>
  );
}

export function AnpitRail() {
  const threads = useVisibleThreadShells();
  const me = (threads[0]?.title ?? "").replace(/'s bot.*$/i, "").toLowerCase();
  const isAdmin = me === ADMIN;
  const team = usePolled<ReadonlyArray<TeamMember>>("team", true, []);
  const specs = usePolled<ReadonlyArray<Spec>>("specs", isAdmin, []);
  const todo = usePolled<ReadonlyArray<TodoItem>>(`todo?person=${me}`, me !== "", []);
  const [canvasOpen, setCanvasOpen] = useState(false);
  const [voiceOpen, setVoiceOpen] = useState(false);
  return (
    <div className="anpit-rail flex h-full min-h-0 flex-col gap-6 overflow-y-auto px-3 pt-12 pb-3 text-sm">
      <div className="flex items-center gap-3 px-1">
        <img src="/anpit-logo.png" alt="anpit" className="size-9 rounded-lg" />
        <div
          className="anpit-wordmark text-base leading-tight font-semibold tracking-tight"
          aria-label="anpit intelligence"
        >
          <span>a</span>
          <span className="anpit-wordmark-rest">npit&nbsp;</span>
          <span>i</span>
          <span className="anpit-wordmark-rest">ntelligence</span>
        </div>
      </div>

      <EnvironmentMap team={team} me={me} />

      {isAdmin ? (
        <button
          type="button"
          onClick={() => setCanvasOpen(true)}
          className="flex items-center justify-between rounded-xl border border-border bg-card px-3 py-2.5 text-left"
        >
          <span>
            <span className="block font-medium">Specs canvas</span>
            <span className="text-muted-foreground block text-xs">admin only</span>
          </span>
          <span className="rounded-full border border-zinc-600 bg-transparent px-2 py-0.5 text-xs text-zinc-300">
            {specs.length}
          </span>
        </button>
      ) : null}

      <div className="mt-auto flex flex-col gap-2 pt-2">
        {voiceOpen ? <VoiceCall person={me} onClose={() => setVoiceOpen(false)} /> : null}
        {me ? (
          <button
            type="button"
            onClick={() => setVoiceOpen((open) => !open)}
            aria-label="Talk to your bot"
            className={`flex items-center justify-center gap-2 rounded-xl px-3 py-2.5 text-[12px] font-medium tracking-wider uppercase ${voiceOpen ? "border border-zinc-500 bg-transparent text-zinc-100" : "bg-zinc-100 text-black"}`}
          >
            <svg viewBox="0 0 24 24" className="size-4" fill="none" stroke="currentColor" strokeWidth="2">
              <rect x="9" y="3" width="6" height="11" rx="3" />
              <path d="M5 11a7 7 0 0 0 14 0M12 18v3" strokeLinecap="round" />
            </svg>
            {voiceOpen ? "End voice call" : "Talk to your bot"}
          </button>
        ) : null}
      </div>
      {me ? <TodoPanel items={todo} /> : null}
      {canvasOpen ? <SpecsCanvas specs={specs} onClose={() => setCanvasOpen(false)} /> : null}
    </div>
  );
}
