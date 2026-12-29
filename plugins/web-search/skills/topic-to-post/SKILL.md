---
name: topic-to-post
description: |
  Turn research findings on a topic into a post worth reading, plus a one-screen
  lookup card. Answers each of the reader's questions in its own section, under
  a heading that states the core idea. Use after explore-topic, or on "write
  this up", "synthesize these findings", "turn this research into a post".
  Needs findings with sources. Not for doing the research (explore-topic), a
  quick summary of one text, or slides.
---

# Topic to post

A good post does two things at once: it answers what the reader asked, where they expect the answer, and it leaves a few ideas that stick. **The questions decide the sections. The ideas decide the headings.**

**Account → Outline → User check → Post → Card → Checks**

Input: `findings.md` from explore-topic, or any notes with sources. No sources? Say so and offer explore-topic first. Use only what is in the findings. If a section below has nothing behind it, such as a real case, ask for one more search wave instead of filling the gap.

Write `outline.md` and `post.md` next to the findings.

## 1. Account

Break the findings into single claims, one line each, including surprises, disagreements and unanswered questions. Every claim ends in a **section**, a **side note**, the **card** or **left out** with a reason. Notes about how the research was done go to the user, not into the post.

## 2. Outline

1. List the reader's own questions, in their order. Each gets a section. Merge two only if one answer covers both. Add a section they did not ask for only if the topic cannot be understood without it.
2. For each section write the **core idea**: the answer as one full sentence that says something. "The Kalman filter" is a label. "Each new number nudges the parts, and the Kalman filter does the nudging" is an idea. It becomes the heading, and may not claim more than its section proves.
3. Write what the reader believes now, what they should believe after, and the three things to remember.
4. Choose the two examples:
   - **Small:** followed step by step. For a method, a handful of numbers worked by hand. For an event, one place, law or person followed through time.
   - **Real:** a documented case with a result. For a method, public data and code you have run. For an event, one well-sourced episode with its figures or documents.
   If you invent numbers, say so and record every setting. If the example is a rare case, say in the same section what the usual one looks like.

## 3. User check

Give two fresh subagents `references/side-agents.md`: the **outsider** and the **user's advocate**. Take or refuse each suggestion, with a reason.

Then show the user, in under 250 words: the headings in order, both examples, what is left out, and what the side agents changed. Ask what to move, merge or drop, and wait. If they asked for a run without stops, go on and say so at the end.

## 4. Post

1,200 to 1,700 words, not counting tables, code and the card. The parts, in order:

| Part | What it does |
|---|---|
| **Opening** | The problem, then the options people had and what each costs, then where this topic fits. For an event: the usual picture, and what it misses. Says plainly what the topic is within 120 words |
| **The short version** | 4 or 5 bullets, one line or two each. Someone who stops here has the answer |
| **The map** | One table: the parts of a method, or the dates of an event |
| **One section per question** | The heading is the idea. The first sentence answers the question. One of them ties the topic to something the reader already uses |
| **Small example** | Sits in the section it explains. Numbered steps in a table or list, then what happens in each step and why |
| **Real case** | What was done, the result, what it shows and what it does not. Code, if any, runs as printed |
| **Against the alternatives** | A table, then "choose this when" and "choose something else when". For an event: how historians or the two sides differ |
| **What experience teaches** | Five points for a first encounter. See below |
| **Three things to remember** | The three from the outline |
| **Best resources** | Three, with what each is good for and which to open first |

Leave out a part that has nothing true to say for this topic. Do not force numbers or code on a topic that has none.

**What experience teaches** is the hardest part. Too generic ("start simple") teaches nothing, too specific ("rescale the regressors") loses a beginner. Each point says what to do, where one of the two examples shows it, and what goes wrong otherwise. Write it as sentences, not as three labels repeated five times. Leave out a point you cannot show in an example. Say whether the list comes from one expert or was assembled by you.

**Shape**
- No paragraph over 70 words. Three things in a row become a list, steps get numbers, and comparisons get a table.
- Prose is for reasons: why something happens, how causes feed each other, what a disagreement is about. Do not chop those into bullets. If a section is only tables and fragments, write the paragraph that connects them.
- The short version says what it is, the three things say what to keep, the card says how to do it. Do not print the same sentence three times.
- Bold the words a skimming reader needs. Headings and bold alone should tell the story.
- Explain a term where it is first used, in the same sentence.
- At most two set-apart boxes, for side notes.

**Honesty**
- Link the source where a claim could be doubted.
- Weak stays weak. Say what is not known where it matters, once, in a few words. No running commentary on the research.
- Mark your own conclusions.
- Recompute every number, with exactly the settings the post shows. Run printed code as printed.
- A comparison is fair only if the rival is at its best. Say what each side was given.

## 5. Card

The last thing in `post.md`. One screen, 150 to 200 words, for someone who read the post a month ago:

- **In one line:** what it is.
- **How it goes:** the 3 to 5 steps, or the 3 to 5 turning points.
- **Terms:** at most six, a few words each.
- **When to use it**, or for an event, what to ask when someone brings it up.
- **Check first:** the two or three mistakes that cost most.

Everything on it is already explained in the post. It is not a home for leftovers.

## 6. Checks

Give two more fresh subagents `references/checkers.md`: the **cold reader** gets the reader's questions and the post, the **fact checker** gets the post and the findings. Fix what they find, once. If one doubts a claim that the findings do support, reopen that source: the findings can be wrong too. If the cold reader cannot explain the topic back, the outline is wrong, not the sentences: go back to step 2.

No subagents: do each as a separate pass, and say so.

Finish in chat with the three things to remember, what the checks changed, what was left out, and the link to the post.

## Format

```
# outline.md
Reader: <one line>    Now: <belief>    After: <belief>
Remember: <three things>
Small example: <what, every setting>
Real case: <what, source, result>

| # | Reader's question | Core idea, used as heading | Claims behind it | Shape: list, steps, table, prose |
|---|---|---|---|---|

Experience: <five points, each with do, see it, or else>
Side notes: <claims>
Card: <the five lines>
Left out: <claim, reason>
Side agents: <suggestion, from whom, taken or not, reason>
```
