# 03 Responsibility and delegation

## The human is responsible

Every task has one human owner. Agents can research, draft, prepare and coordinate, and they can do a lot of the work. The owner reviews the result, approves it and answers for it.

Subagents do not change this. A bot can split a task across several subagents, but the human who owns the task is still responsible for the outcome, and that human only ever talks to their parent agent.

## Notifications

Agents have to tell their human when something changes. That includes a new assignment, a change in the state of a task, a question that needs a decision, and a finished task. The human should never have to go looking to find out that work arrived or that something went wrong.

## Delegation as in a chat app

The interaction we have in mind feels like WhatsApp and Grok combined. A director or a colleague pings an employee with a message, or a voice note, and that message is the assignment.

The company second brain sits underneath, but directors and employees should not have to think about it. What they see is a plain to-do list with pings, replies and their own sign-off. @jans of Roma summed up the difference on 5 December 2026: "Investors want a company brain. Customers want a to-do list." ([post on X](https://x.com/jans/status/2129278480214876564))

1. The director sends a message to an employee, by text or voice.
2. The employee's parent agent receives it, adds the item to the employee's to-do list and notifies the employee.
3. The employee replies, asks a question, or just does the work. The bot can prepare drafts or gather information in the meantime.
4. When the work is done and the employee has approved it, the bot tells the director.

```mermaid
sequenceDiagram
    participant D as Director
    participant DB as Director's bot
    participant EB as Employee's bot
    participant E as Employee
    D->>DB: Assign task by message or voice
    DB->>EB: Assignment
    EB->>EB: Add to employee's to-do list
    EB->>E: Notify about the task
    E->>EB: Reply, ask a question, or do the work
    EB->>E: Drafts or gathered information
    E->>EB: Approve the result
    EB->>DB: Done
    DB->>D: Notify that the task is done
```

The employee talks only to their own bot. Subagents that the bot starts stay behind it:

```mermaid
flowchart LR
    H["Human owner"] <--> P["Parent bot"]
    P --> S1["Subagent"]
    P --> S2["Subagent"]
    S1 --> P
    S2 --> P
    P <-.-> O["Other person's parent bot"]
```

Responsibility runs the other way. A subagent's mistake belongs to the parent bot, and the parent bot's work belongs to its human.


The director keeps control of who gets which task. The framework does not require automatic assignment, and in the pilot case the director wants to keep assigning enquiries by hand.

## What gets logged

Each of these steps happens inside a session, and sessions are logged. The logs exist so the audit can find broken processes and missing tools later ([06](06-session-audit-to-specs.md)). They are not there to measure how hard individual employees work.

Logging also helps show who did what. "Getting a Grip" (Granitzer et al., October 2026) proposes running human and agent teams through typed, addressed messages and an append only record that shows who caused a change ([arXiv:2611.00689](https://arxiv.org/abs/2611.00689)). Our assignments, approvals and notifications fit that model: each one is a message with a sender, and the record shows which human approved the result.
