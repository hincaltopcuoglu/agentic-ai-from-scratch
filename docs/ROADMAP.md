# Roadmap — Agentic AI from Scratch

_Last updated: 2026-12-11_

This roadmap tracks both the technical build and the learning sequence. Statuses describe the work completed so far, not whether a YouTube video has already been recorded or published.

## Phase 1 — Foundations and architecture

**Status: Core learning completed**

- [x] Distinguish a conventional LLM application from an agent.
- [x] Understand the agent's control loop and responsibility boundaries.
- [x] Establish a small Python project and API client.
- [x] Keep credentials in environment configuration.

## Phase 2 — Tool calling and execution boundary

**Status: Implemented**

- [x] Define a common tool interface.
- [x] Implement calculator and current-time tools.
- [x] Describe tools with API function schemas.
- [x] Register tools centrally.
- [x] Dispatch model-requested tool calls through Python.
- [x] Return tool results using the matching tool-call IDs.
- [ ] Strengthen schema validation and malformed-argument handling.

## Phase 3 — Agent loop

**Status: Implemented**

- [x] Implement the model → tool call → observation → model cycle.
- [x] Add a maximum iteration limit.
- [x] Add a separate maximum tool-call limit.
- [x] Handle tool responses and final model responses.

## Phase 4 — Reliability and retry policy

**Status: Initial implementation completed**

- [x] Separate expected tool errors from unexpected internal errors.
- [x] Prevent an identical failed tool call from being retried indefinitely.
- [x] Test retry prevention with a deterministic failure.
- [ ] Canonicalize JSON arguments when identifying repeated calls.
- [ ] Expand automated tests for failure paths and malformed tool requests.

## Phase 5 — Planning

**Status: In progress**

### Concepts
- [x] Reactive execution versus explicit planning.
- [x] Direct planning, dynamic planning, and replanning.
- [x] Structured task plans.
- [x] Task dependencies and dependency graphs.
- [x] Sequential versus parallel eligibility.
- [x] Planner, Validator, and Executor responsibilities.

### Scheduling
- [x] Understand topological sorting.
- [x] Implement Kahn's algorithm in a standalone exercise.
- [x] Detect cycles.
- [x] Preserve the original plan by copying dependency lists.
- [ ] Add input validation: unique task IDs, valid dependency IDs, no self-dependencies.
- [ ] Add automated tests for topological sorting.
- [ ] Derive execution levels / ready batches.
- [ ] Distinguish scheduling from execution.
- [ ] Implement bounded parallel execution for independent tasks.
- [ ] Define how task outputs are stored and referenced by dependent tasks.
- [ ] Integrate the planner/scheduler with the agent only after the components are tested.

## Phase 6 — State and memory

**Status: Not started**

- [ ] Define run state and task state.
- [ ] Distinguish conversation history from execution state.
- [ ] Store task outputs in a structured result store.
- [ ] Resolve references to previous task outputs safely.
- [ ] Consider persistence, recovery, and auditability.
- [ ] Define memory scope, retention, and retrieval policy.

## Phase 7 — Autonomous agent

**Status: Not started**

- [ ] Define the agent's goal and allowed action space.
- [ ] Add explicit stop conditions.
- [ ] Add budgets for time, iterations, tokens, and tool calls.
- [ ] Add approval gates for consequential actions.
- [ ] Add observability and traceable execution records.
- [ ] Test failure recovery and safe termination.

## Phase 8 — Multi-agent architecture

**Status: Not started**

- [ ] Identify when multiple agents are justified.
- [ ] Define agent roles and boundaries.
- [ ] Define message and result contracts.
- [ ] Coordinate shared state and task ownership.
- [ ] Handle disagreement, failure, and termination.
- [ ] Compare centralized orchestration with peer coordination.

## Phase 9 — Frameworks and interoperability

**Status: Later study**

Only after the fundamentals are implemented and understood:

- [ ] Compare the from-scratch implementation with LangGraph.
- [ ] Evaluate other orchestration frameworks where relevant.
- [ ] Study MCP as a tool/context interoperability protocol.
- [ ] Compare framework abstractions with the project's own components.

---

## Immediate next session

1. Review the current `topological_sort.py`.
2. Add validation for malformed task graphs.
3. Add focused tests for:
   - a simple chain;
   - independent tasks;
   - a diamond dependency graph;
   - a cycle;
   - an unknown dependency ID;
   - duplicate task IDs.
4. Derive execution batches (for the example graph: `[1]`, then `[2, 3]`, then `[4]`).
5. Only then discuss `concurrent.futures` and bounded parallel execution.

## Definition of done for a phase

A phase is not considered complete merely because the concept has been discussed. Where applicable, it should have:

- a clear explanation and documented design;
- working implementation;
- tests or a repeatable verification procedure;
- known limitations recorded;
- a Git commit;
- a decision about whether it is ready to become a YouTube episode.
