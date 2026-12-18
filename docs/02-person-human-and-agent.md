# 02 Person: human and agent

In this framework a person inside the company is one human plus one bot. The two count as a single entity. When the director "pings Ana", the message reaches Ana's bot, and Ana and her bot deal with it together.

## The parent agent

The bot that belongs to a person is their parent agent. The human talks only to their own parent agent. They do not chat with other people's bots, and they do not talk to subagents.

The parent agent can start subagents for work that runs in parallel or needs a special skill, for example checking a listing feed while another subagent drafts a reply. Subagents work under the parent agent and report back to it. From the outside they are part of the same person, and they do not change who is accountable. If a subagent gets something wrong, the parent agent owns it toward the human, and the human owns it toward the company.

## Talking between people

When one person needs something from another, the request goes from their parent agent to the other person's parent agent. The receiving bot adds it to its human's to-do list and tells them about it. Neither human has to talk to the other's bot directly.

This keeps the boundaries simple. Each bot knows its own human, its human's permissions and the company rules, and requests from outside arrive as messages with a sender, not as someone else's agent reaching into its data.

## Why one bot per person

A shared company assistant would be easier to set up, but it blurs who asked for what and who approved it. Giving each person their own bot keeps a clear line from every action back to one human. It also matches how people already work: everyone has their own inbox, their own chat account and their own list of things to do.
