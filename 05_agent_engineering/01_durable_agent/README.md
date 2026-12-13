
# 01 - Durable Research Agent

## Problem

Imagine an AI agent receives this request:

"Research three Python libraries, compare their features, and prepare a recommendation report."

The agent starts researching but crashes after completing two steps.

When restarted, it should recover its previous progress and continue instead of starting everything again.

## Objective

Build a Python application that supports persistent workflow execution and recovery.

## Learning Objectives

1. Agent lifecycle
2. Task and step modeling
3. Database persistence
4. SQLAlchemy
5. State management
6. Crash recovery
7. Retry mechanisms
8. Idempotency
9. Automated testing

## Initial Architecture

- Task: Represents the overall user request.
- TaskStep: Represents an individual execution step.
- Database: Stores execution state and results.
- Agent: Coordinates workflow execution.

## Implementation Roadmap

### Phase 1 - Data Modeling
- Create Task model.
- Create TaskStep model.
- Define relationships and statuses.

### Phase 2 - Persistence
- Configure SQLite.
- Save tasks and steps.
- Persist execution results.

### Phase 3 - Execution
- Execute steps sequentially.
- Update execution statuses.
- Save results after completion.

### Phase 4 - Crash Recovery
- Simulate application crashes.
- Restart the application.
- Recover unfinished steps.
- Avoid repeating completed steps.

### Phase 5 - Testing
- Test normal execution.
- Test failure scenarios.
- Test application restart.
- Verify recovery behavior.

## Technology

- Python
- SQLAlchemy
- SQLite
- pytest

## Current Status

Not started.

## Future Improvements

- Real LLM integration
- Tool calling
- PostgreSQL
- Retry policies
- Idempotency
- LangGraph
- Observability
