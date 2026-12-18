# 07 Shared canvas

The shared canvas is the place where the SMB and the outside software company meet. Specs from the audit, and from any direct feature requests, appear there. The software company reads them, asks questions, builds the tools and ships them back.

```mermaid
flowchart TB
    S["Logged bot sessions"] --> A["Async audit"]
    A --> F["Findings: broken processes, repeated ad hoc runs, missing tools"]
    FR["Direct feature requests"] --> SP["Specs"]
    F --> SP
    SP --> AD{"Admin or authorised employee reviews"}
    AD --> CV["Shared canvas"]
    CV --> SW["Software company builds the tool"]
    SW --> T["Tool goes back into daily work"]
```


## Why an outside company

Many small businesses do not want to become software companies. They want tools that work and someone who is responsible when a tool breaks. The canvas lets them keep that arrangement: the business describes its problems through its daily work, and the software company stays responsible for the code.

This is also where the framework meets the hackathon's "Beyond the Terminal" challenge, which asks for a shared workspace where a team and its AI coding agents run a client project together without a terminal.

## Plug and play

The canvas is a concept, not a specific product. It could be a board, a folder of markdown specs in a shared repository, or a dashboard. What matters is that specs arrive in one place, carry enough detail to build from, and show their status from proposed to shipped.

## Who can see it

Not every employee sees the specs or the canvas. Access belongs to the company admins and to employees the admin has authorised. Everyone else keeps working with their own bot as usual. Limiting access keeps half finished ideas and internal process details from spreading through the company, and it gives the admin one place to decide which specs go to the software company.
