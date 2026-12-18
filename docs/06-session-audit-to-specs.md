# 06 Session audit to specs

Every session between a human and their bot is logged. An audit reads those logs and looks for places where the work keeps going wrong: steps people repeat by hand, tasks that sit blocked, workarounds that come back again and again, and tools that are missing. Each finding can become a spec for a tool that would fix it. Those specs describe the next deterministic tools the outside software partner should build, which is how daily work in the bots closes the loop back to new tools.

## Compared with task mining tools

Some enterprise tools already turn observed work into specs for automation. Worktrace AI observes screens and maps processes, and says each opportunity becomes an agent specification ([Worktrace](https://www.worktrace.ai/platform)). Voxera has AI interview employees, with screen sharing, and produces an agent specification ([Voxera](https://voxera.us/)). Infrastruct sends observer agents to shadow employees and promises an automation roadmap in 14 days ([Infrastruct](https://www.infrastructs.com/)).

Our audit does not record screens, interview anyone or shadow employees. It reads the bot sessions employees already use for their work, and it looks for broken processes and for repeated ad hoc agent runs that should be turned into deterministic tools. Nothing extra is captured about the employee, and the findings are about the process.

## Why turn repeated agent runs into tools

Research on production agents gives a cost and reliability case for this. Progressive Crystallization (Arun Malik, Microsoft, July 2026) moves repeatedly validated agent behaviour into deterministic workflows. In a production system handling cloud networking incidents, the deterministic share rose from 0% to 45% over eight months, and the agent cost per incident fell by more than 70% ([arXiv:2607.07052](https://arxiv.org/abs/2607.07052)). FlashScript (USC and Microsoft, October 2026) compiles a successful agent run into a program. On 120 analytics tasks the compiled programs were correct and made the same tool calls on every run, while using about 70 times fewer input tokens than a skill guided agent whose runs varied ([arXiv:2610.33876](https://arxiv.org/abs/2610.33876)).

Both papers work on agent traces inside technical systems. Our proposal is to use the same idea on the sessions of non tech employees and hand the resulting specs to an outside software partner.

## The audit can run later

The audit does not have to run live. It can go through the logs at the end of the day or once a week, whichever suits the company. Running it later is also cheaper and easier to review, because a person can look at the findings before any of them becomes a spec.

## Finding broken processes, not watching workers

The audit looks at processes and tools. It does not score employees, rank them or report on how fast anyone works. We decided against using the logs to track workers. Tracking would raise GDPR problems and, in Austria and Germany, questions for the works council (Betriebsrat), and staff would have good reasons to distrust the system. An audit that points at a process that wastes everyone's time is easier to accept and more useful to the business.

In practice this means findings are written about the process ("listing copy is rewritten by hand for three portals several times a week"), not about the person who did the rewriting.

## From finding to spec

A spec describes the problem, how often it shows up, what the tool should do, which data it may use and how anyone would check that it works. Specs go to the shared canvas ([07](07-shared-canvas.md)), where the software company picks them up.

## Open question: feature requests

People may also want to ask for a feature directly. At the same time, a general agent with a terminal can often solve a one-off problem with a script, and later those ad hoc solutions could be gathered up and turned into proper, deterministic tools. We are not sure yet which path should be the main one. Both can exist side by side, and we want the pilot to show which one produces better specs.
