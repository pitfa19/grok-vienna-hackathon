---
id: director
name: Director
role: director
bot: bot:director
permissions: [assign_tasks, approve_specs, approve_ship, read_all_tasks]
---
# Director + bot:director

Receives buyer enquiries and assigns each to one estate agent. Approves specs and tool releases.

One human and one bot, counted as one person. Director talks only to bot:director and is responsible for
everything bot:director does. Other people's bots reach Director through messages with a named sender.
