---
id: C1-factory
lane: C
title: Factory: approved spec -> Grok Build headless -> eval -> branch
status: proposed
human: null
agent: none
branch: card/C1-factory
paths: [factory/]
depends_on: [contracts]
updated: 2026-12-18T15:50
---
The software company box. Uses grok -p headless; streams its JSON into events.

## Done when
An approved spec produces tools/<name>/tool.py on a branch, eval results are logged, and a ship approval is requested. Fallback: Grok tool loop writes the file.

## Requests

## Log
- 15:50 created (proposed)
