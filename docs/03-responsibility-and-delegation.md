# 03 Responsibility and delegation

## The human is responsible

Every task has one human owner. Agents can research, draft, prepare and coordinate, and they can do a lot of the work. The owner reviews the result, approves it and answers for it.

Subagents do not change this. A bot can split a task across several subagents, but the human who owns the task is still responsible for the outcome, and that human only ever talks to their parent agent.

## Notifications

Agents have to tell their human when something changes. That includes a new assignment, a change in the state of a task, a question that needs a decision, and a finished task. The human should never have to go looking to find out that work arrived or that something went wrong.

## Delegation as in a chat app

The interaction we have in mind feels like WhatsApp and Grok combined. A director or a colleague pings an employee with a message, or a voice note, and that message is the assignment.

1. The director sends a message to an employee, by text or voice.
2. The employee's parent agent receives it, adds the item to the employee's to-do list and notifies the employee.
3. The employee replies, asks a question, or just does the work. The bot can prepare drafts or gather information in the meantime.
4. When the work is done and the employee has approved it, the bot tells the director.

The director keeps control of who gets which task. The framework does not require automatic assignment, and in the pilot case the director wants to keep assigning enquiries by hand.

## What gets logged

Each of these steps happens inside a session, and sessions are logged. The logs exist so the audit can find broken processes and missing tools later ([06](06-session-audit-to-specs.md)). They are not there to measure how hard individual employees work.
