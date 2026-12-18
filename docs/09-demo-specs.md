# 09 Demo specs

We write the specs before choosing tools. This document lists what the hackathon demo has to do, which data rules it has to keep, and how we decide whether it passes. The tools come after that.

## What the demo has to show

The demo leads with the closed loop. Daily work in the employees' bots produces a spec for the next deterministic tool the outside software partner should build, and that spec shows up on the shared canvas. One bot per employee is part of how the loop works, but it is not the point of the demo, because personal agents for every employee already exist in enterprise products such as RetoolOS, YC's qm, OneCLI and Block's Buzz ([01](01-overview.md)).

To the people in the demo, the system should look like WhatsApp plus Grok: a to-do list with pings, replies and a human sign-off, even though the company second brain sits underneath.

The audit runs on the logged bot sessions after the work is done. It does not record screens or interview employees, unlike task mining tools such as Worktrace AI, Voxera and Infrastruct ([06](06-session-audit-to-specs.md)).

## Functional requirements

- The director can assign a buyer enquiry to one estate agent by message or voice. The agent's bot adds it to the to-do list and notifies the agent.
- The assigned agent's bot prepares a suggested reply to the buyer, with matching alternatives from the listing feed.
- The bot can ask a consulted colleague's bot about one property. The colleague sees only that question.
- The estate agent can review, edit, approve or reject a draft. Nothing goes to a buyer without the agent's approval.
- The estate agent confirms viewings.
- Sessions are logged, and an audit that runs afterwards can produce a spec from a repeated manual step or a repeated ad hoc agent run.
- Specs appear on a shared canvas that only admins and authorised employees can open.

## Data rules

- The demo runs on synthetic enquiries and listings, plus a dated, read only copy of a listing feed.
- Buyer enquiries and anything derived from them stay private.
- Only approved public listing data goes to a shared or cloud model.
- Hard constraints and permissions are checked in code.
- Text from buyers or feeds cannot choose tools, recipients or models.

## Pass or fail gates

| Gate | Pass condition |
|---|---|
| Hard constraints | Zero exact matches that break a hard constraint (sold, unknown availability, wrong city, missing price under a strict cap) |
| Strict budgets | Zero over budget listings in a strict cap draft unless the estate agent added them |
| Facts | Zero claims in approved text that the sources do not support |
| Access | Zero reads of an enquiry by an estate agent who is not assigned to it or consulted on it |
| Private data | Zero private fields in requests to, or logs of, shared or cloud models |
| Viewings | A viewing is confirmed only by the estate agent, never by the system |
| Closed loop | At least one spec on the shared canvas comes from the logged bot sessions, and it names the repeated step it came from |
| No surveillance | The audit uses only the bot session logs, with no screen recording, and its findings describe processes rather than people |

We also measure the time from a forwarded enquiry to an approved reply, because that is what the brokerage wants to see. We have no target number yet.

Test cases should include one enquiry held back from development, together with the reply an estate agent wrote for it, and synthetic cases for an over budget listing, a wrong city, a withdrawn listing, an ambiguous request and a private note placed next to public facts.

## Candidate tools

One possible set of tools for the instance: Grok Bots, or the Pi harness, with a private model hosted in the EU for buyer data, a cloud model for approved public listing copy, and a voice provider such as Mazed for the director's assignments. All of these can be swapped. If another tool meets the requirements and passes the gates, it fits the framework just as well.
