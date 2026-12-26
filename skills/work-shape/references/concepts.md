# Concepts

Use this to explain the ideas. Lead with the question each one answers, then an example from the user's own work.

## Definitions

- **Context engineering: what does it see?** Giving the model the right information for the next step. Curate, don't collect.
- **Harness engineering: what can it do?** Shaping everything around the model: rules, skills, tools, permissions, hooks, memory, interface, feedback. "Please don't edit this" is a prompt. Making the file read-only is a harness.
- **Loop engineering: when does it stop?** Act, check, adjust, repeat until a check passes or a limit is hit. The worker doesn't decide for itself that it's finished.
- **Graph engineering: who does what next?** Jobs, the order they run in, and what passes between them, laid out before anything runs.

An agent graph maps how *work* moves. A *knowledge graph* maps how *information* connects. They are different things.

## One example, four layers

Handling a refund email:

- **Context:** the order, the refund policy and this email, not the whole mailbox.
- **Harness:** a refund tool whose own code refuses anything above a set amount.
- **Loop:** redraft the reply until it passes the policy checklist, three tries at most.
- **Graph:** classify → look up the order → draft → check → a person approves large refunds.

## Kinds of loop

| Kind | Driven by | In Claude Code |
|---|---|---|
| Turn-based | Claude judging its own work | A skill with a verify step |
| Goal-based | A measurable target | `/goal` |
| Time-based | A clock | `/loop`, `/schedule` |
| Proactive | An event | An automation reacting to a ticket or a failed build |

## Where people disagree

- **Loop vs graph.** Some separate them by one agent vs several, others by whether the path is known in advance. This skill uses the second test, because a graph can include plain code and human approvals.
- **Is a graph just an old workflow?** Largely yes: it is a flowchart. What's new is that steps can be model calls and the model can choose a branch, which is why checks matter more.
- **Order to adopt them.** Context and harness first, then loops, then graphs. Most tasks never need the last two.
- **Agents running around the clock.** Useful for a few teams with very large codebases. For most people, a run of 30 minutes to a few hours, with a review at the end, is plenty.

## Sources

Distilled from AI-generated notes on these videos, not from full transcripts. Treat figures and quotes as unverified.

- Agent loops and "lock your finish line": https://www.youtube.com/watch?v=EuzYhzB0vbI
- Harness engineering in four layers (Austin Marchese): https://www.youtube.com/watch?v=bIYWxYm5cOY
- Loops vs graphs (AI with Lyubomir): https://www.youtube.com/watch?v=w2HL2RauMwE
- Loop vs graph engineering (Sean Chen): https://www.youtube.com/watch?v=IMLwvK08JVc
- Graph engineering in plain English (Greg Isenberg): https://www.youtube.com/watch?v=JWhICz1QR8M
- Graphs and verification (AI Labs): https://www.youtube.com/watch?v=H7t3uUp3HVw
- Context, harness, loop and graph together: https://www.youtube.com/watch?v=sQuDVPH92KA
