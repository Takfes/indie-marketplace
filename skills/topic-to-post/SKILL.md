---
name: topic-to-post
description: |
  Turn research findings on a topic into a post worth reading, plus a lookup
  card. Finds the few core ideas behind the findings, checks them with the
  user, then writes a Medium-style post around one running example. Use after
  explore-topic, or on "write this up", "synthesize these findings", "turn
  this research into a post". Needs findings with sources. Not for doing the
  research (explore-topic), a quick summary of one text, or slides.
---

# Topic to post

Findings answer questions one by one. A post makes a few ideas stick. The work is in finding those ideas, not in the prose.

**Account → Core ideas → User check → Post → Card → Checks**

Input: `findings.md` from explore-topic, or any notes with sources. No sources? Say so and offer explore-topic first. Use only what is in the findings. Do not search.

Write two files next to the findings, in the formats at the end: `ideas.md` and `post.md`.

## 1. Account

Break the findings into single claims, one line each, including the surprises, disagreements and unanswered questions. One answer often holds three or four claims. Notes about how the research was done are for the author: keep them out of the post and tell the user.

Every claim ends in one place: a **core** idea, a **side note**, the **card**, or **left out** with a reason. Nothing disappears silently.

## 2. Core ideas

Three to five. Group claims by the idea they support, not by the question they answered.

- Write each as a full sentence that says something. "Limits" is a label. "A shop that never changes teaches you nothing" is an idea.
- Test each one: without it, could the reader still explain the topic? If yes, it is a side note.
- One of them must say plainly what the thing is.
- At most half may be warnings or limits.
- Keep facts the reader must have, such as what happened when, out of the ideas. They go in one short table near the top.
- Order them so each needs only what came before. Where the order is free, put the one that changes the reader's mind most first.

Then write three lines: what the reader probably believes now, what they should believe at the end, and one sentence they could repeat to someone.

**Pick one running example** that can carry most of the ideas, changing one thing at a time. It can be a small table, or for a topic without numbers one place, person or episode followed all the way through. Say where it has to stop. If you invent numbers, choose plausible ones and record every setting in `ideas.md`, so someone else gets the same result. If the findings hold a real case with real results, use it once beside the invented one.

## 3. User check

First give two fresh subagents `references/side-agents.md`: the **outsider** and the **user's advocate**. Take or refuse each suggestion, with a reason.

Then show the user, in under 250 words: the ideas in order, the example, what goes on the card, what is left out, and what the side agents changed. Ask what to move, merge or drop, and wait. If they asked for a run without stops, go on and say so at the end.

## 4. Post

900 to 1,300 words, not counting tables, boxes and the card.

- Put a question early that the last idea answers.
- Open with a surprise or puzzle from the findings. Say plainly what the topic is within the first 150 words.
- Headings are the ideas. Read alone, they tell the story.
- Side notes go in at most three set-apart boxes, one point each. The post must work without them.
- Link the source where a claim could be doubted.
- Put a disagreement where it changes what the reader would think or do, not in a section of its own.
- **Weak stays weak.** An unanswered question is never "beyond the scope of this post". Mark your own conclusions in plain words, in headings too. A heading may not say more than its section proves. Give one short caveat where it matters, not a running commentary on the research.
- Invented examples are fine if you say so and recompute every number. They cannot stand in for a missing answer. A general statement about the topic may not hold for your example, so check before tying them together.
- Close with the sentence to repeat and up to three questions to ask when meeting the topic again.

## 5. Card

At the end of `post.md`, 400 words at most. For looking things up, not for reading: terms in one line each, versions or key dates in a table, common confusions, when to use what, what is still unanswered, and the three best resources with what each is good for. Claims that did not fit the post live here.

## 6. Checks

Give two more fresh subagents `references/checkers.md`: the **cold reader** gets only the post, the **fact checker** gets the post and the findings. Fix what they find, once. If one doubts a claim that the findings do support, reopen that source: the findings can be wrong too. If the cold reader cannot explain the topic back, the ideas are wrong, not the sentences: go back to step 2.

No subagents: do each as a separate pass, and say so.

Finish in chat with the sentence to repeat, what the checks changed, what was left out, and the link to the post.

## Formats

```
# ideas.md
Reader: <one line>    Now: <belief>    After: <belief>    Repeat: <sentence>
Example: <what, and where it stops>

| # | Core idea | Claims behind it | What changes in the example |
|---|---|---|---|

Side notes: <claim, and the idea it sits beside>
Card: <claims>
Left out: <claim, reason>
Side agents: <suggestion, from whom, taken or not, reason>
```
