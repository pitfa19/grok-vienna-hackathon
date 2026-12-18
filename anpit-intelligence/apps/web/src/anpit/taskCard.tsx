import { useState } from "react";

import { cn } from "~/lib/utils";

export type BotMessageKind = "task" | "question" | "answer" | "done";

export interface BotMessage {
  readonly kind: BotMessageKind;
  readonly label: string;
  readonly body: string;
}

const BOT_PREFIX = /^\s*\[(TASK|QUESTION|ANSWER|DONE) from ([^\]\n]+)\]\s*/i;

const KIND_NAMES: Record<BotMessageKind, string> = {
  task: "Task",
  question: "Question",
  answer: "Answer",
  done: "Done",
};

const KIND_CLASS_NAMES: Record<BotMessageKind, { card: string; label: string }> = {
  task: {
    card: "border-amber-500/40 bg-amber-500/8",
    label: "bg-amber-500/15 text-amber-700 dark:text-amber-300",
  },
  question: {
    card: "border-sky-500/40 bg-sky-500/8",
    label: "bg-sky-500/15 text-sky-700 dark:text-sky-300",
  },
  answer: {
    card: "border-sky-500/40 bg-sky-500/8",
    label: "bg-sky-500/15 text-sky-700 dark:text-sky-300",
  },
  done: {
    card: "border-emerald-500/40 bg-emerald-500/8",
    label: "bg-emerald-500/15 text-emerald-700 dark:text-emerald-300",
  },
};

function isBotMessageKind(value: string): value is BotMessageKind {
  return value === "task" || value === "question" || value === "answer" || value === "done";
}

/** A colleague's bot marks its messages with a bracket prefix such as "[TASK from Ivan]". */
export function parseBotMessage(text: string): BotMessage | null {
  const match = BOT_PREFIX.exec(text);
  if (match === null) return null;
  const kind = (match[1] ?? "").toLowerCase();
  const sender = (match[2] ?? "").trim();
  if (!isBotMessageKind(kind) || sender === "") return null;
  return {
    kind,
    label: `${KIND_NAMES[kind]} from ${sender}`,
    body: text.slice(match[0].length).trim(),
  };
}

const CLAMP_LINES = 8;
const CLAMP_CHARS = 560;

export function BotMessageCard({
  message,
  className,
}: {
  message: BotMessage;
  className?: string;
}) {
  const [expanded, setExpanded] = useState(false);
  const classNames = KIND_CLASS_NAMES[message.kind];
  const long =
    message.body.length > CLAMP_CHARS || message.body.split("\n").length > CLAMP_LINES;
  const toggleLabel = expanded ? "Show less" : "Show full message";
  return (
    <div
      className={cn(
        "min-w-0 max-w-[80%] rounded-2xl border px-3 py-2.5 text-left text-sm text-message-foreground",
        classNames.card,
        className,
      )}
      data-bot-message-kind={message.kind}
    >
      <span
        className={cn(
          "inline-block rounded-full px-2 py-0.5 text-xs font-medium leading-4",
          classNames.label,
        )}
      >
        {message.label}
      </span>
      {message.body === "" ? null : (
        <p
          className={cn(
            "mt-1.5 whitespace-pre-wrap wrap-anywhere leading-relaxed",
            long && !expanded && "line-clamp-8",
          )}
        >
          {message.body}
        </p>
      )}
      {long ? (
        <button
          type="button"
          aria-expanded={expanded}
          data-scroll-anchor-ignore
          onClick={() => setExpanded((value) => !value)}
          className="mt-1 text-xs text-muted-foreground hover:text-foreground focus-visible:outline-2 focus-visible:outline-ring"
        >
          {toggleLabel}
        </button>
      ) : null}
    </div>
  );
}
