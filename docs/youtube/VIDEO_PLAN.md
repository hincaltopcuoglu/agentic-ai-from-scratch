# YouTube Video Plan — Agentic AI from Scratch

_Last updated: 2026-12-11_

## Series positioning

**Working title:** Agentic AI from Scratch  
**Subtitle:** Building an Agent step by step with Python

### Audience

Developers, data scientists, and technically curious learners who know some Python and want to understand how agentic systems work beneath framework abstractions.

### Editorial promise

Build a real, small Agentic AI system incrementally. Explain the architecture and engineering trade-offs, implement the components in Python, test them, and document what works and what remains incomplete.

This is not a claim that the project is production-ready. Clearly distinguish educational prototypes from production-grade systems.

### Format for each episode

1. Problem and motivation.
2. Concepts and architecture.
3. Implementation walkthrough.
4. Tests and observed behavior.
5. Engineering trade-offs and limitations.
6. Summary and next episode.

Use the actual repository state for demonstrations. Do not present planned features as implemented.

## Proposed episode sequence

The sequence below is an editorial proposal. Combine or split episodes based on recording length and how much material is genuinely ready.

| Episode | Working title | Main content | Readiness |
|---|---|---|---|
| 1 | What Is an AI Agent? | LLM application vs agent; tool-using agent mental model | Outline needed |
| 2 | Project Setup and First Architecture | Python environment, API client, project structure, configuration | Outline needed |
| 3 | Tool Calling from First Principles | Function schemas, model-generated tool requests, tool-call IDs | Outline needed |
| 4 | Tool Registry and Dispatcher | Base tool interface, registry, dispatch boundary | Outline needed |
| 5 | Building the Agent Loop | Model → action → observation → repeat; stopping limits | Outline needed |
| 6 | Error Handling and Retry Policies | Expected vs unexpected errors; failed-call prevention | Outline needed |
| 7 | Planning: From Reactive Agent to Planned Tasks | Explicit plans, planner/validator/executor roles | In progress |
| 8 | Task Dependencies and Dependency Graphs | Prerequisites, independent tasks, dependency graphs | In progress |
| 9 | Topological Sorting with Kahn's Algorithm | Ready tasks, queue, dependency updates, cycle detection | Technically tested; script needed |
| 10 | From Task Scheduling to Parallel Execution | Execution batches, sequential vs parallel, bounded concurrency | Not started |
| 11 | State and Memory | Run state, task results, references, persistence | Not started |
| 12 | Building a More Autonomous Agent | Policies, budgets, stop conditions, approval gates | Not started |
| 13 | Multi-Agent Systems | Roles, coordination, shared state, failure handling | Not started |
| 14 | From Scratch to Frameworks | Compare the implementation with selected frameworks and MCP | Not started |

## Episode production checklist

For each episode, create a folder or Markdown script containing:

- [ ] Episode objective: what will the viewer understand or build?
- [ ] Prerequisites.
- [ ] Opening problem or motivating example.
- [ ] Key concepts and diagrams.
- [ ] Exact code files/commits to demonstrate.
- [ ] Commands and tests to run on screen.
- [ ] Expected outputs.
- [ ] Known limitations and caveats.
- [ ] Recap and next-episode teaser.
- [ ] Video title, description, chapters, and GitHub links.
- [ ] Verify that no API key, private information, or sensitive terminal output appears in the recording.

## Suggested episode script template

See `EPISODE_TEMPLATE.md`.

## Recording principles

- Record from a known Git commit or tag so the demonstration is reproducible.
- Start with the problem, not with a long code dump.
- Explain why a component exists before showing its implementation.
- Show tests and real outputs; do not fake success screens.
- Keep secrets out of terminal recordings and editor views.
- Mark experimental or incomplete code honestly.
- Add the repository commit/tag associated with each episode to the video description.

## Current production decision

The project has enough implemented material to begin outlining the first episodes. However, the technical work has not automatically become finished video scripts. The next step is to create episode outlines from the actual code and verify each demonstration before recording.
