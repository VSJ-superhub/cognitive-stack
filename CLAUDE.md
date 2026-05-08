# Cognitive Stack — Meta Router MCP Server

## What This Is

A single MCP server (`cognitive_stack`) that acts as a meta-router in front of 7 cognitive layer servers. Claude calls one tool (`route`) with a task description; the router fans out to the right layer(s) in the right order and returns a unified result.

## Architecture

```
Claude → route(task: str)
    ├── Memory.recall()       — if task needs prior context
    ├── Perception.analyze()  — if task asks "what does X do"
    ├── Reasoning.infer()     — if task is ambiguous or needs explanation
    ├── Decision.score()      — if task asks "should I / which"
    ├── Planning.sequence()   — if task is multi-step
    ├── Action.execute()      — if task needs to trigger something
    └── Communication.draft() — if task needs output formatted for humans
```

## Routing Logic

Rule-based keyword/intent matching — no ML required:

| Trigger keywords | Layer(s) called |
|---|---|
| remember, recall, what did, last time | Memory |
| what is, what does, explain, describe | Perception |
| analyze, infer, why, because | Reasoning |
| should I, which, score, rank, decide | Decision |
| plan, steps, sequence, how to | Planning |
| run, execute, trigger, do | Action |
| write, draft, summarize, format | Communication |

Multi-keyword tasks fan out to multiple layers in dependency order (Memory → Perception → Reasoning → Decision → Planning → Action → Communication).

## Layer Servers

Each cognitive layer is a separate MCP server. The meta-router calls them as sub-clients. Initially the layers can be stubs that return placeholder responses — the router wiring is the deliverable.

## Stack

- Python + FastMCP (or plain `mcp` SDK)
- `src/server.py` — meta router MCP server, exposes `route` and `status` tools
- `src/router.py` — keyword matching + fan-out logic
- `src/layers/` — one module per layer (memory, decision, perception, action, planning, communication, reasoning)
- `.mcp.json` — MCP server config
- `pyproject.toml`
