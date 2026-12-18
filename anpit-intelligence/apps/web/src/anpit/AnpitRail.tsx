// anpit intelligence: the slim rail that replaces T3 Code's thread sidebar.
// One instance is one person's bot, so there is no thread list. The rail shows the team instead:
// every person, and the machine their bot runs on, read live from each instance's T3 environment.
import { useEffect, useState } from "react";

import { useVisibleThreadShells } from "../state/entities";

interface TeamMember {
  readonly key: string;
  readonly name: string;
  readonly role: string;
  readonly port: number;
}

interface TeamStatus {
  readonly machine: string | null;
  readonly online: boolean;
}

const POLL_MS = 10_000;

function useTeam(): ReadonlyArray<TeamMember & TeamStatus> {
  const [team, setTeam] = useState<ReadonlyArray<TeamMember>>([]);
  const [status, setStatus] = useState<Record<string, TeamStatus>>({});

  useEffect(() => {
    let cancelled = false;
    void fetch("/anpit-team.json")
      .then((response) => response.json())
      .then((members: ReadonlyArray<TeamMember>) => {
        if (!cancelled) setTeam(members);
      })
      .catch(() => undefined);
    return () => {
      cancelled = true;
    };
  }, []);

  useEffect(() => {
    if (team.length === 0) return;
    let cancelled = false;
    const probe = () => {
      for (const member of team) {
        // Each instance answers for itself, so a bot that moves to another machine shows that machine.
        const url = `${window.location.protocol}//${window.location.hostname}:${member.port}/.well-known/t3/environment`;
        void fetch(url)
          .then((response) => response.json())
          .then((environment: { readonly label?: string }) => ({
            machine: environment.label ?? null,
            online: true,
          }))
          .catch(() => ({ machine: null, online: false }))
          .then((next) => {
            if (!cancelled) setStatus((current) => ({ ...current, [member.key]: next }));
          });
      }
    };
    probe();
    const timer = window.setInterval(probe, POLL_MS);
    return () => {
      cancelled = true;
      window.clearInterval(timer);
    };
  }, [team]);

  return team.map((member) => ({
    ...member,
    ...(status[member.key] ?? { machine: null, online: false }),
  }));
}

export function AnpitRail() {
  const threads = useVisibleThreadShells();
  const me = (threads[0]?.title ?? "").replace(/'s bot.*$/i, "").toLowerCase();
  const team = useTeam();
  return (
    <div className="anpit-rail flex h-full min-h-0 flex-col gap-6 px-4 pt-12 pb-4 text-sm">
      <div className="flex items-center gap-3">
        <img src="/anpit-logo.png" alt="anpit" className="size-9 rounded-lg" />
        <div className="text-base leading-tight font-semibold tracking-tight">
          anpit intelligence
        </div>
      </div>
      <div className="flex flex-col gap-2">
        <div className="text-muted-foreground text-[11px] font-semibold tracking-wider uppercase">
          Team
        </div>
        {team.map((member) => {
          const isMe = member.key === me;
          return (
            <div
              key={member.key}
              className={`rounded-lg border p-3 ${isMe ? "border-border bg-card" : "border-transparent"}`}
            >
              <div className="flex items-center gap-2">
                <span
                  className={`inline-block size-2 rounded-full ${member.online ? "bg-emerald-500" : "bg-zinc-500"}`}
                />
                <span className="font-medium">{member.name}</span>
                {isMe ? <span className="text-muted-foreground text-xs">you</span> : null}
              </div>
              <div className="text-muted-foreground mt-1 text-xs">{member.role}</div>
              <div className="text-muted-foreground text-xs">
                {member.online ? (member.machine ?? "online") : "offline"}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
