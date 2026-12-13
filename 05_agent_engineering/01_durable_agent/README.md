# 01 — Durable Research Agent

[← Back to Agent Engineering](../README.md)

## Problem

Imagine an AI agent receives this request:

"Research three Python libraries, compare their features, and prepare a recommendation report."

The agent starts researching but crashes after completing two steps.

When restarted, it should recover its previous progress and continue instead of starting everything again.

## Objective

Build a Python application that supports persistent workflow execution, state management, and recovery from failures.

## Architecture

The initial implementation uses three main components:

- **Task:** Represents the overall user request and its execution status.
- **TaskStep:** Represents an individual step in the workflow, including its status and result.
- **Database:** Stores tasks, steps, execution states, timestamps, and results.

A runner coordinates the sequential execution of task steps.

## Implementation

### Phase 1 — Data Modeling

- [x] Create the Task model.
- [x] Create the TaskStep model.
- [x] Define one-to-many relationships.
- [x] Define execution statuses.

### Phase 2 — Persistence

- [x] Configure SQLite with SQLAlchemy.
- [x] Persist tasks and steps.
- [x] Save execution results.
- [x] Persist state changes independently.

### Phase 3 — Execution

- [x] Execute steps sequentially.
- [x] Update execution statuses.
- [x] Save results after completion.
- [x] Skip previously completed steps.

### Phase 4 — Crash Recovery

- [x] Simulate execution interruption.
- [x] Restart the application.
- [x] Recover unfinished steps.
- [x] Avoid repeating completed steps.
- [x] Persist step and task failures.

### Phase 5 — Testing

- [x] Test normal execution.
- [x] Test failure scenarios.
- [x] Test application restart.
- [x] Verify recovery behavior.

## Concepts Learned

- SQLAlchemy ORM and relationships
- Database sessions and transactions
- Persistent workflow state
- Sequential execution
- Durable execution
- Crash recovery
- Failure propagation
- Materialized state

## Technology

- Python 3.12+
- uv
- SQLAlchemy
- SQLite
- pytest

## Current Status

**Core implementation completed.**

The application can execute a multi-step workflow, persist progress, recover after interruption, skip completed steps, and record failures.

## Known Limitations

- Failed steps do not yet have an explicit retry mechanism.
- Idempotency is not implemented.
- Unexpected process termination can leave a step in the `running` state.
- Execution is sequential; parallel execution is not supported.
- The workflow uses simulated operations rather than real LLM calls.

## Future Improvements

- Explicit retry policies and maximum attempts
- Idempotent step execution
- Recovery of interrupted `running` steps
- Automated tests with pytest
- Real LLM integration
- Tool calling
- PostgreSQL support
- Observability and execution tracing
- Exploring LangGraph integration