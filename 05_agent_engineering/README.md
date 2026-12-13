# 05 — Agent Engineering

This module explores the engineering foundations of AI agents, focusing on execution, state management, persistence, and reliability.

The goal is to understand how to build agents that can execute multi-step workflows, maintain state, recover from failures, and interact with external systems.

## Projects

| Project | Topics | Status |
|---|---|---|
| [01 — Durable Agent](01_durable_agent/README.md) | Workflow execution, persistence, state management, crash recovery | Completed |

## Concepts Covered

- Sequential workflow execution
- Task and step state management
- SQLAlchemy ORM and database persistence
- Durable execution
- Crash recovery
- Failure handling and propagation
- Materialized workflow state

## Future Topics

- Idempotency and retry policies
- Parallel task execution
- Agent tool execution
- Human-in-the-loop workflows
- Long-running agent processes

## Environment

- Python 3.12+
- uv
- SQLAlchemy
- SQLite
- pytest