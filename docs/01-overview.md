# 01 Overview

[Working Title] is a framework for companies where people and AI agents do work together. It covers the technical side (agents, logs, specs, tools), the social side (who talks to whom, who gets told what) and the business side (who builds and maintains the software). All three come back to one question: who is responsible for work when humans use AI agents inside a company?

## Who it is for

The main users are small and medium businesses that are not software companies. Their directors and staff know their own work well, but they do not write code, and most of them will never open a terminal. When they need a new tool, they hire someone outside to build it.

On the other side is a software company that builds and maintains those tools over time. anpit is one such company. We have built software for SMBs for a while and are now starting to give them AI, and this framework is our proposal for how that second part should work.

The framework tries to connect the two without asking the SMB to manage code. The business keeps working the way it already does, through messages and conversations. The software company stays responsible for the code.

## The parts

Each person in the company is one human and one bot, treated as a single entity ([02](02-person-human-and-agent.md)). The human is responsible for the work, and tasks move between people through their bots, much like messages in a chat app ([03](03-responsibility-and-delegation.md)). Every pair works from the company's second brain, under rules about which data may go where ([04](04-company-second-brain.md)). People reach their bots through messaging, voice or generated interfaces, and that layer can be replaced without changing the rest ([05](05-interface-plugin.md)).

Sessions are logged. An audit reads the logs, not necessarily as they happen, and looks for repeated manual steps, blocked tasks and missing tools. Each finding becomes a spec ([06](06-session-audit-to-specs.md)). The specs appear on a shared canvas that the software company uses to build the tools ([07](07-shared-canvas.md)).

## Why we wrote it this way

Plenty of products already help developers run coding agents, and that part of the market is crowded. Fewer products help a director of a small business hand out work to staff who each have an agent, and fewer still close the loop from daily work back to new tools. Today that loop usually runs through a person: a consultant or a forward deployed engineer watches how a client works and writes the requirements by hand. We think agents can do a good part of that observation, as long as a human still decides what gets built and a software company still builds it.

## Status

This is a proposal, not a finished product. The pilot case in [08](08-pilot-case.md) is the first real setting we want to test it in, and the demo specs in [09](09-demo-specs.md) say what a first instance has to prove. Some design questions are still open, and the documents say so where they come up. The biggest one is how new tool requests should reach the specs: through explicit feature requests from employees, through the audit, or both ([06](06-session-audit-to-specs.md)).
