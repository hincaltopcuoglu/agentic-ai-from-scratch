# Project State — Agentic AI from Scratch

_Last updated: 2026-12-11_

## 1. Project purpose

Build an Agentic AI system from scratch in Python, using an OpenAI-compatible API and a deliberately small tool set. The project emphasizes engineering fundamentals: explicit control flow, tool boundaries, validation, failure handling, planning, and observable execution.

The project is also being developed as the basis for a part-by-part YouTube educational series.

## 2. Development environment

- OS: macOS (Apple Silicon / M1)
- Python: 3.14.x
- Environment: `uv` + project `.venv`
- Editor: Neovim
- Model provider: MiniMax, OpenAI-compatible API
- API base URL: `https://api.minimax.io/v1`
- Model: `MiniMax-M3.1-Flash`
- Credentials: `MINIMAX_API_KEY` is loaded from `.env`; `.env` must remain excluded from Git.

Never place API keys or other secrets in source files, logs, screenshots, video recordings, or Git history.

## 3. Current architecture

The current agent uses API-native function/tool calling. The model proposes structured tool calls; Python code validates the tool name and executes the registered implementation. The model does not directly execute arbitrary Python.

Main components:

- `llm_client.py`: configures the OpenAI-compatible client.
- `tool_schemas.py`: describes available tools to the model.
- `tools/base.py`: shared abstract tool interface.
- `tools/calculator.py`: restricted arithmetic evaluator using Python's AST.
- `tools/current_time.py`: returns the current time in the Europe/Istanbul timezone.
- `tools/exceptions.py`: expected tool error hierarchy.
- `registry.py`: registers and retrieves available tools.
- `dispatcher.py`: resolves a requested tool and executes it.
- `agent.py`: runs the model/tool interaction loop.
- `test_*.py`: tests for tools and agent behavior.

### High-level flow

```text
User
  |
  v
Agent
  |
  v
LLM API ---- tool call request ----+
  ^                                |
  |                                v
  +---- tool result <---- Dispatcher
                              |
                              v
                         Tool Registry
                              |
                              v
                         Tool.execute()
```

## 4. Implemented capabilities

### Tool layer

- A shared `BaseTool` interface is in place.
- `CalculatorTool` supports a restricted set of arithmetic AST nodes/operators rather than using `eval`.
- `CurrentTimeTool` returns Istanbul-local time.
- Tools are registered centrally in `ToolRegistry`.
- `ToolDispatcher` looks up the requested tool and executes it.
- Expected tool errors are represented through the `ToolError` hierarchy.

### Tool calling and agent loop

- Tool schemas are supplied to the model through the API.
- Tool calls are dispatched by Python.
- Tool results are returned to the model using tool messages with matching `tool_call_id` values.
- The agent has separate limits for model-loop iterations and total tool calls.
- Expected tool errors can be returned to the model for explanation.
- Unexpected internal exceptions stop execution with a controlled error response.

### Retry prevention

- The agent records failed tool calls during a run.
- An identical failed call is blocked if the model requests it again.
- The failed-call set is cleared at the beginning of each new `run()`.
- The retry-prevention behavior has been manually tested with a division-by-zero request.

Current implementation note: the call identity currently uses the tool name and raw serialized argument string. A future hardening step is to canonicalize parsed JSON arguments (for example, sorted keys and compact separators), so semantically identical JSON with different formatting is treated as the same call.

## 5. Planning work completed so far

The project has started the Planning stage.

Concepts covered:

- Reactive tool-calling loop versus explicit planning.
- Direct planning, dynamic planning, and replanning.
- Task dependencies and dependency graphs.
- Sequential versus potentially parallel tasks.
- Planner, Validator, and Executor responsibilities.
- Structured, machine-readable plans.
- Topological sorting and Kahn's algorithm.
- Cycle detection through incomplete processing.

A standalone `topological_sort.py` exercise was developed and tested.

The example dependency graph is:

```python
tasks = [
    {"task_id": 1, "depends_on": []},
    {"task_id": 2, "depends_on": [1]},
    {"task_id": 3, "depends_on": [1]},
    {"task_id": 4, "depends_on": [2, 3]},
]
```

One valid topological order is `[1, 2, 3, 4]`; `[1, 3, 2, 4]` is also valid.

The implementation was improved to work on copied dependency lists, preserving the original task plan. The normal-order and cycle-detection tests were confirmed by the user.

Important distinction: topological sorting determines a valid ordering. It does not itself execute tasks in parallel.

## 6. Current status

| Area | Status |
|---|---|
| Basic tool-using agent | Implemented |
| Tool registry and dispatcher | Implemented |
| Tool calling loop | Implemented |
| Iteration and tool-call limits | Implemented |
| Expected/unexpected error handling | Implemented |
| Failed-call retry prevention | Implemented and manually tested |
| Planning concepts | Covered |
| Kahn topological sort exercise | Implemented and tested |
| Preserve original dependency plan | Implemented and tested |
| Parallel task execution | Not implemented |
| Planner output validation | Not implemented as a complete component |
| State and memory | Not started |
| Autonomous execution policies | Not started |
| Multi-agent architecture | Not started |

## 7. Known follow-up engineering items

These are follow-up items, not claims that the current implementation is broken:

1. Canonicalize tool-call arguments before comparing failed-call identities.
2. Decide where JSON decoding and schema/argument validation should occur, and ensure malformed JSON is handled as a controlled tool error.
3. Validate plans before execution:
   - task IDs are unique;
   - every dependency refers to an existing task;
   - tasks do not depend on themselves;
   - tool names are registered;
   - arguments match each tool's schema;
   - cycles are rejected.
4. Keep the original plan immutable during scheduling/execution.
5. Separate dependency scheduling from actual tool execution.
6. Add automated tests for the planning/scheduling components.

## 8. Immediate next step

Continue Planning with the distinction between:

- **Topological order:** one valid linear ordering of tasks.
- **Execution levels / ready batches:** groups of tasks that can run after the same prerequisites are satisfied.
- **Parallel execution:** actually running independent tasks concurrently, for example with `concurrent.futures` where appropriate.

Do not integrate parallel execution into `agent.py` until the scheduling model and its tests are clear.

## 9. Working agreement

- Teach and build incrementally.
- Explain the engineering reason before introducing code.
- Give one focused task at a time and wait for the user's result.
- Do not skip ahead while the user is still testing a step.
- Prefer small targeted code changes over replacing whole files.
- Preserve the user's opportunity to write and understand the code.
- When debugging, provide focused snippets when requested.
- Keep the project state and roadmap updated at the end of meaningful work sessions.
