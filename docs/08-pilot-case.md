# 08 Pilot case

Our first real world pilot candidate is a real estate brokerage on the Croatian coast with about 27 employees. It is described here without its name or any identifying details, because no pilot agreement has been signed and the brokerage has not agreed to be named. All examples below are made up.

## How enquiries move today

Buyer enquiries arrive by email at the director, who forwards each one by hand to an estate agent. The brokerage wants to see a demo on its own examples before talking about commercial terms, and it wants to know how much time the agents would save.

## Roles

The director receives buyer enquiries and assigns each one to a single estate agent.

The assigned estate agent owns the whole enquiry, even when it covers properties listed by different colleagues. They review and edit suggested replies, decide when a reply goes out, confirm viewings, decide whether to offer alternatives above the buyer's budget, and can save facts they have checked to the private property record.

A consulted colleague is the estate agent who listed a property the buyer asked about. The assigned agent's bot asks the colleague's bot about that property. The colleague sees only the question about their listing and never the buyer's conversation. Estate agents who were not assigned the enquiry cannot read it at all. This is the "human talks only to their parent agent" rule in practice, with access limited to what each person needs.

## What the brokerage asked for

1. Suggested replies to buyers. The measure is the time from the forwarded enquiry to the reply the estate agent approves.
2. Alternative properties from the brokerage's current listing feed, an XML export. The demo uses a dated, read only copy of it. Hard constraints are enforced in code: a sold listing, a listing with unknown availability, or a listing with no price when the buyer set a strict cap cannot count as a match. An alternative above a strict budget is shown to the estate agent with its price and the difference ("€10k above budget") and stays out of the buyer's draft until the agent adds it. When the buyer gave a soft budget ("around €250k"), the draft may include it with the same note.
3. Three different descriptions of one listing, made from one approved public fact sheet: a short version for property portals, a longer narrative version for the website, and a short summary for buyers. Every fact from the source has to be kept, no amenity may be invented, and no private note may appear.

Two more rules come from the same discussions. Only the estate agent confirms a viewing; a listing marked available in the feed says nothing about whether an appointment is booked. And private notes are shown to the assigned estate agent with their source and date, but they never go into a buyer's draft until the agent has checked them.

## Demo story

The director assigns a buyer enquiry to an estate agent by voice or message. The estate agent's bot adds it to the to-do list and tells the agent. The bot, using subagents where it helps, drafts a reply, looks up matching alternatives in the listing feed and asks a consulted colleague's bot about one detail of a property. The estate agent reviews the draft, fixes what needs fixing, approves it and owns the reply.

Later, the audit goes through the sessions and notices that listing copy keeps being rewritten by hand for three different portals. It writes a spec for a tool that produces the three descriptions from one fact sheet, and the spec appears on the shared canvas for the software company.

The demo shows the loop from [01](01-overview.md) on one real kind of business: work moves between people through their bots, a human stays responsible, and a repeated chore turns into a spec.

```mermaid
sequenceDiagram
    participant D as Director
    participant AB as Assigned agent's bot
    participant CB as Consulted colleague's bot
    participant C as Consulted colleague
    participant A as Assigned estate agent
    participant AU as Async audit
    participant CV as Shared canvas
    D->>AB: Assign buyer enquiry by voice or message
    AB->>A: Add to to-do list and notify
    AB->>AB: Draft reply and find alternatives, with subagents if needed
    AB->>CB: Question about one property
    CB->>C: Show only that question
    C->>CB: Answer
    CB->>AB: Answer about that property
    AB->>A: Draft for review
    A->>AB: Edit, approve, own the reply
    AU->>AU: Find listing copy rewritten by hand for three portals
    AU->>CV: Spec for a tool that writes three descriptions
```

