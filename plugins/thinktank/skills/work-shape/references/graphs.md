# Graph patterns

A graph has **jobs** (one owner, one output each), **arrows** (what waits for what) and **state** (the shared record, here a folder of Markdown files).

## Contents

- [Is it worth it?](#is-it-worth-it)
- [Diamond](#diamond): research and decisions
- [Pipeline](#pipeline): building something
- [Review panel](#review-panel): checking something important
- [Rules for every graph](#rules-for-every-graph)
- [Three ways to run one](#three-ways-to-run-one)

## Is it worth it?

Look for several of these: multiple steps, multiple sources, work that can run in parallel, a need for independent checking, real risk, a human approval. With only one or two, use a prompt or a loop.

## Diamond

For "should we do X?", comparisons and research.

```
question → plan → research A ┐
                  research B ├→ skeptic → merge → you decide
                  research C ┘
```

| Step | Writes | Job |
|---|---|---|
| Plan | `plan.md` | Split the question into 2–4 lanes that don't overlap |
| Research (parallel) | `research-<lane>.md` | Findings with sources, and what it couldn't find |
| Skeptic | `review.md` | Attack the evidence: stale, weak, missing or overconfident |
| Merge | `recommendation.md` | One page built from what survived, open doubts included |

The skeptic sees the research files, not the reasoning behind them.

## Pipeline

For building something with known stages.

```
plan → build ⟲ until checks pass → fresh review → fix → you approve
```

"Build" is a loop inside a graph, so give it its own check and limit. The reviewer gets the diff and the plan only. After fixes, rerun the checks.

## Review panel

For something important that is already finished.

```
work → reviewer: correctness ┐
       reviewer: security    ├→ merge into one ranked list → you decide
       reviewer: simplicity  ┘
```

Give each reviewer one angle. The merge step removes duplicates, drops claims without evidence, and ranks the rest.

## Rules for every graph

- **Check at the joins.** An error in one step flows silently into the next, so check a step's output before anything builds on it.
- **Hand over files, not chat history.** Each step names what it reads and writes. That also leaves a trail, and lets you restart from the step that failed.
- **Run things in parallel only when they're independent.** Two agents editing the same files need separate worktrees.
- **A parallel stage is as slow as its slowest branch.**
- **Say what happens when a step fails:** retry once, continue and note the gap, or stop.
- **Remove any step whose output nobody uses.**

## Three ways to run one

1. **By hand:** a separate chat per step, passing files between them. Do this first.
2. **In Claude Code:** subagents that each write their own file. This is enough for most work.
3. **Orchestrated:** Claude Code dynamic workflows, LangGraph or n8n. Only for a stable procedure that runs often, or that must resume after a crash.
