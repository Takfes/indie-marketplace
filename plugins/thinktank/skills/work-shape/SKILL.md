---
name: work-shape
description: |
  Decide how a piece of work should be run with AI before starting it: a plain
  prompt, a loop (retry until a check passes), or a graph (separate jobs with
  handoffs). Returns a short, ready-to-run brief with finish line, limit,
  reviewer and approval point. Use on "how should I approach this with Claude",
  "loop or graph", "should I use subagents", "is this worth automating", or
  "what is harness/loop/graph engineering".
---

# Work shape

Pick the simplest setup that will do the job, then hand over something runnable.

| Layer | Question it answers | Fails when |
|---|---|---|
| Context | What does it see? | Too little: it guesses. Too much: it loses the thread. |
| Harness | What can it do? | It does something it never should have been able to do. |
| Loop | When does it stop? | It stops too early, or never. |
| Graph | Who does what next? | One bad step quietly spoils the rest. |

These are layers, not rivals. Loops and graphs run inside a harness, and one step of a graph can be a loop.

## Scope

- Does: choose the shape and write the brief. Starts the work only when asked.
- Not for: building a scheduled or unattended loop (`claude-loop-engineering`), or attacking finished work (`adversarial-review`).
- Small, clear task: say "just prompt it", give the prompt, and stop. No ceremony.

Two entry points:

- **A task to run** → [Choose](#choose), then [Brief](#brief).
- **A question about the ideas** → answer from `references/concepts.md`.

## Choose

Take the answers from the conversation and the repo. Ask only for what is missing and would change the choice, three questions at most, in one message.

1. **Can something other than the worker check "done"?** A test, a build, a number, a screenshot against a spec, a rubric.
2. **Are the steps known before starting?**
3. **Does it split into jobs that need separate context, independent judgment, or can run at the same time?**

First match wins:

| Situation | Shape |
|---|---|
| One pass will probably do it, or the user will judge it by eye | **Prompt** |
| Jobs need separating (3 = yes) and the steps are known | **Graph** |
| The path is unknown, but "done" can be checked | **Loop** |
| The path is unknown and "done" can't be checked | **Prompt**, one step at a time, with the user judging. Offer to work out a check first. |
| The steps are known, but one job can do them all | **Prompt**, or a **skill** if it recurs |

Then adjust:

- **Known path vs unknown path is what separates a graph from a loop**, not the number of agents.
- Prefer the smaller shape when it's close. More agents cost more tokens and add places to fail: ten steps that each work 95% of the time all succeed only about 60% of the time.
- A step with one right answer (lookup, calculation, format check) should be ordinary code, not a model call.
- Something that repeats but still changes each time should be a skill. Make it a graph once the procedure has stopped changing.

## Brief

Reply with this, leaving out rows that don't apply:

```
Shape:       prompt | loop | graph, and the one reason that decided it
Goal:        the output, in one sentence
Finish line: what is checked, and the evidence that proves it
Limit:       max attempts, time or spend, and what happens on hitting it
Reviewer:    who checks it, never the context that did the work
You approve: what waits for the user
Needs first: any tool, access or permission the task depends on
Run this:    the exact prompt or command
```

**Finish line.** "Good", "clean" and "until satisfied" are not finish lines. Use, in order of preference: a pass/fail command, a screenshot check against named criteria, a rubric with a minimum score marked by a separate reviewer, the user's decision. Name what must not change too ("no test is deleted or weakened"), or the check can be passed by cheating.

**Limit.** Every loop has one. Five attempts is a sensible start. On hitting it: stop, and report what was tried and what still fails.

**Reviewer.** A fresh subagent or session that gets the work and the criteria, not the conversation. Use a strong model here; save cheaper ones for the worker steps. Skip it when a pass/fail command fully settles the question.

**You approve.** Always the user's call: spending money, publishing or sending, deleting, production changes, merging.

### Loop

Give a ready command:

```
/goal <check> passes, shown by running <command>, and <what must not change>. Stop after 5 attempts and report what still fails.
```

`/goal` is judged from what appears in the conversation, so the condition must name output Claude will actually show. For work spanning sessions, keep progress in a file rather than in the chat. For anything on a schedule or unattended, hand over to `claude-loop-engineering` if it is installed.

### Graph

Read `references/graphs.md` and adapt the smallest pattern that fits. First run: by hand and supervised, one Markdown file per step. Automate only after it has worked a few times.
