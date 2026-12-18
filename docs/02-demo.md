# 02 The demo

## The case

Our first pilot candidate is a real estate brokerage on the Croatian coast with about 27 employees. It is not named here, because no pilot agreement is signed. Every name, enquiry and listing in this repo is made up.

Today buyer enquiries arrive by email at the director, who forwards each one by hand to an estate agent. The brokerage wants to see a demo on its own kind of examples and to know how much time its agents would save.

## The story

Three people, three bots: Ivan the director, and the estate agents Ana and Marko.

![Sequence: the director hands an enquiry to Ana](../images/usecase-sequence.png)

## What one person sees

Each person opens their own instance of anpit intelligence. It has one chat that never ends, no sessions and no coding controls.

![Ana's screen: slim rail with to-do list, one chat, a task card](../images/app-screen.png)

## How it is put together

![Three instances that message each other, with app, engine and voice below](../images/architecture.png)

| Part | In the demo |
|---|---|
| App | anpit intelligence, a fork of T3 Code (MIT) in [`anpit-intelligence/`](../anpit-intelligence/). The coding UI is hidden, not deleted |
| Instances | Three, one per person. For the demo all run on one machine, and each can move to its own device over ssh |
| One bot per instance | One endless conversation. The person's rules open it |
| Messaging | T3 Code's own thread messaging between instances |
| Tasks | A message from another bot is drawn as a card from its sender and added to the to-do list |
| Director only | The specs canvas. The director's bot reads the other chats and writes specs |
| Voice | Mazed Percept-1 in place of dictation |
| Engine | Claude. Grok Build, Codex, Gemini or a local model are a setting |
| Data | [`seed/`](../seed/): a listing feed, two enquiries, private notes |

## Rules of the demo

- Synthetic data only.
- There are no approval steps. The bot relays tasks and answers, and the person handles the work.
- A bot never sends anything to a buyer.
- A question to a colleague's bot is about one listing and carries no buyer details.
- Bots are kept apart by folder, not by a sandbox. We do not claim hard isolation.

## Status on 18 December 2026, 17:10

Verified today, on the first prototype with Grok Build as the engine (since removed from the repo, see the git history):

- The director's message became a task for Ana. Her bot wrote its own script to match listings, asked Marko's bot two questions and prepared a reply.
- Sold listings, listings with no price and listings in the wrong city were left out. A confidential price in Marko's notes did not reach Ana's reply.
- An audit over the logged sessions wrote two specs. One cited that the same matching script was written by hand for both enquiries.

Not verified at the time of writing:

- The three instances of the fork messaging each other.
- Percept-1 inside the fork.
- Building a tool from a spec.

## Not in the demo, needed for a pilot

- Hard rules checked in code: no sold listing, no listing over a strict budget, no private note in a buyer reply.
- A private model hosted in the EU for buyer data, and a cloud model only for approved public listing text.
- A measured time from forwarded enquiry to sent reply, which is the number the brokerage asked for.
