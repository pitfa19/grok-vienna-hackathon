# Demo: the whole loop, with the feedback loop as the star

Based on Fabijan's loop diagram (`docs/` on PR #1). The whitespace is box 6: **tools → gen UI**.

> 16:2x: voice (Percept-1) dropped, we submit to Imploa. The director works in the dashboard; every approval is a click there.
Today a human FDE watches a client struggle and writes a ticket. We automate that loop, with a human
approving each step.

## Story (synthetic real-estate brokerage, Fabijan's pilot case, no real data)

| # | Box | What the judges see (≈ 2 min) |
|---|---|---|
| 1 | Non-tech company → gen UI | Director in the dashboard: assigns the Split enquiry to Ana. Ana's bot puts it on her list and tells her. Dashboard shows the live feed. |
| 2 | Work + logging | Ana's bot drafts a reply and finds alternatives. Ana approves it on a "Needs you" card. Every step lands in `events.jsonl`. |
| 3 | Audit → specs | Audit agent (Grok) reads the log: "listing copy rewritten by hand 3× today". Writes `specs/spec-listing-copy.md`. Director approves it with one click. |
| 4 | Software company | Factory picks up the approved spec, runs **Grok Build headless** on a branch, runs the eval, opens a PR. Feed shows Grok Build working. |
| 5 | Output → tools | Director approves "ship". The tool appears in the dashboard; Ana uses it. |
| 6 | **Feedback loop** | The tool throws on a listing with no price. The runner logs `tool_exception`. The audit turns it into a **spec delta + new eval case**. A "Needs you" card appears in the dashboard: the tool failed twice on listings without a price, here is the fix. Director clicks Approve. Grok Build patches, the eval goes green, v2 ships. Loop closed, human on every gate. |

Closing line: invitation to Imploa (Fabijan's doc 10).

## Build

Fabijan is the only one writing code. Frane, Lovro and Josip work on the demo, the video and the submission.
The build plan is the open GitHub issue labelled `spec`. No internal cut-offs or freezes apply any more.
The only fixed time is the organisers' deadline: submit before **18:00**.
