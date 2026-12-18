# 05 Interface plug-in

In this framework the agents are also the interface. A director or an employee does not learn a new application to hand out work or review a draft. They talk to their own bot, by message, by voice, or through an interface the bot generates for the task at hand.

Whatever the channel, the interface should feel like WhatsApp plus Grok. The company second brain works under the hood, while the director or employee sees a plain to-do list with pings, replies and a human sign-off. @jans of Roma put it this way on 5 December 2026: "Investors want a company brain. Customers want a to-do list." ([post on X](https://x.com/jans/status/2129278480214876564))

## What the layer has to do

- Take a message or voice note and turn it into an assignment for the right person's bot.
- Notify people about assignments, changes and finished work.
- Show drafts, alternatives and open questions in a form the human can review and approve quickly. For some tasks that is a short message; for others it is a generated screen with the options side by side.
- Let the human approve, edit or reject, so the approval is clearly theirs.

## One proposal, kept pluggable

The interface is a plug-in. The framework describes what it must do and leaves the choice of product open.

For the hackathon instance we propose one combination: Grok Bots as the bots for each person, together with a voice provider. Mazed and its Percept-1 model are the voice option available at the event. This is a proposal for one instance. Another company could use a different bot platform, a different voice provider or no voice at all, and the rest of the framework would stay the same.

We define the specs for the demo first and pick the tools that fit them afterwards ([09](09-demo-specs.md)). If a better voice or interface tool appears later, it replaces this one without a redesign.
