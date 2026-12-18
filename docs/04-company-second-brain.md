# 04 Company second brain

Every human and bot pair is grounded in the company's second brain and works from it. The second brain holds what the company knows: its processes, records, documents, listings, past decisions and the rules people agreed on. A bot that drafts a reply or prepares a task takes its facts from there, and it should be able to say where a fact came from.

## Data boundaries

Not everything in the second brain can be seen by everyone, and not everything can be sent to every model. anpit's own design for its AI product keeps private operational data apart from approved public data, and the framework takes over that pattern.

- Private operational data, such as customer enquiries and private notes, stays in the private part. Anything derived from it, including summaries of a customer's criteria or budget, is private too.
- Only data that a human has approved as public can go to the shared part or to an outside cloud model.
- Moving data from private to shared needs an explicit human approval. Nothing crosses that line on its own.

```mermaid
flowchart LR
    U["Untrusted input: customer emails, listing feeds"] --> DC["Deterministic controller: permissions, hard constraints, model choice"]
    DC --> PKB["Private part: enquiries, private notes, derived data"]
    PKB --> PM["Private model"]
    PKB --> HG{"Human approval to share"}
    HG -- approved public data only --> SKB["Shared part: approved public data"]
    SKB --> CM["Shared or cloud model"]
```


## Rules in code, not in prompts

Permissions and hard constraints are enforced by ordinary deterministic code. A prompt that asks a model to respect a budget or a permission is not enough, because the model can ignore it.

Untrusted input gets the same treatment. Emails from customers, listing feeds and other outside text can contain instructions or false claims. They are data to be read, and they cannot choose which tools run, who receives a result or which model sees it. Those choices belong to the code and to the human action that started the workflow.

## Conflicts

When two sources disagree, the bot shows both to the human owner, with the source and date of each, and leaves the disputed point open in any draft. A newer timestamp does not settle the conflict by itself. The human decides.

## Access between people

A bot reads only what its human is allowed to read. When one person's bot asks another person's bot a question, the answer covers that question and nothing more. The pilot case has a concrete example: a colleague asked about one of their listings sees that question, not the buyer's full conversation ([08](08-pilot-case.md)).
