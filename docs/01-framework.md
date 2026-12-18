# 01 The framework

The framework answers one question: who is responsible for work when people use AI agents inside a company?

It is written for small and medium businesses that are not software companies. Their staff know their own work well, do not write code, and will never open a terminal. When they need a new tool, they hire someone outside to build it.

## One human, one bot

Each person in the company is one human plus one bot. The two count as a single entity.

- The human talks only to their own bot. They never chat with a colleague's bot.
- The bot can start helpers for parallel work. From the outside they are still that one person.
- If the bot gets something wrong, the human answers for it toward the company.

One bot per person keeps a clear line from every action back to one human. A shared company assistant blurs who asked for what.

## Handing work around

Work moves the way it does in a chat app.

1. The director tells their bot to give a task to an employee.
2. The employee's bot receives it, puts it on the employee's to-do list and tells them.
3. The employee handles it. Their bot can ask a colleague's bot one question on the way.
4. When the employee says it is done, their bot tells the director.

The bot relays and prepares. The person decides and does the work. The director keeps choosing who gets which task.

## Company data

Every bot works from the company's own data and reads only what its human may read: a shared part and that person's private part. A question to a colleague's bot carries the question and nothing else. Text from customers and outside feeds is data to read. It cannot give a bot instructions.

## The loop

![Loop from daily work to new tools](../images/tool-loop.png)

Every chat between a person and their bot is kept. An audit reads the chats later, at the end of a day or a week. It looks for steps people repeat by hand, tasks that sit blocked and tools that are missing.

The audit writes about processes, never about people. It does not score or rank anyone. Tracking workers would raise GDPR problems and, in Austria and Germany, questions for the works council.

Each finding becomes a spec: the problem, how often it shows up, what the tool should do, which data it may use and how to check that it works. Specs land on a canvas that only the director and authorised staff can open. An outside software company builds the tool from the spec and stays responsible for the code.

## Parts that can be swapped

The framework names what each part must do. The tool that fills it is a choice for one instance.

| Part | What it must do | Today's instance |
|---|---|---|
| Person bot | One agent per human, acting for that human only | One T3 Code thread per person, with Claude as the engine |
| Messaging between bots | Carry a task or a question with a named sender | T3 Code's own thread messaging, shown as task cards |
| Voice | Turn speech into a message for the speaker's own bot | Mazed Percept-1 |
| Screen | One chat, a to-do list, generated views | anpit intelligence, a fork of T3 Code |
| Company data | A shared part and a private part per person | One folder per person plus a shared folder |
| Session log | Keep every chat where the audit can read it | T3 Code keeps each conversation |
| Audit | Find repeated manual work, write specs | The director's bot reads the other chats |
| Canvas | Show specs to the director only | Specs list in the director's instance |
| Tool builder | Build the tool from a spec | Not built today. An outside software company and its coding agents |

## Open question

People may also want to ask for a tool directly, and a bot with a terminal can often solve a one-off problem with a script. We do not know yet whether direct requests or the audit should be the main source of specs. A pilot should show which one produces better specs.
