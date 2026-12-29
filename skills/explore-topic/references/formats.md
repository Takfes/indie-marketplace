# File formats

## tree.md

```
# <Topic>
Purpose: <learn | decide | produce>, <one line>
Reader: <field, level, what they already use, why now> (stated | guessed)
Spirit: <what their questions are really after>
Depth: standard (3 waves after steering)
Phase: seed | grow | steering | peak | settle | draft
Must answer: <ids, fixed at steering>

- 1 What is it, and what is it not? [settled, w1] The same members, seen again and again
  - 1.1 How is it unlike ordinary regression? [settled, w1] It knows which rows share a member
- 2 How is it unlike time series? [settled, w1] It learns across members too
  - 2.1 Does the past carry over? [settled, w2, from E9] Not in the standard form
    - 2.1.1 What breaks if it does? [open, from E14]
- 3 Which tool runs it fastest? [parked: about tools, not the concept]

| Wave | Phase | Searched | Raised | Settled | Open after | Changed in the draft |
|---|---|---|---|---|---|---|
```

Each question has one parent. If a second finding raises it too, add "also from E<n>".

## trace.md

```
## 2.1 Does the past carry over? (wave 2)
Raised by: <seed | ladder | user | spirit | E9, what the finding said>
Query: <exact text; one line per retry, with why the last one failed>
Came back: <mix and quality of results, even if poor>
Opened: <each page, linked>
Stood out: <surprise, gap or disagreement>
Understood now: <one or two plain sentences>
Led to: <new questions, admitted or parked, with the reason>
```

A search that found nothing stays in the trace. Never list a page nobody opened.

## evidence.md

```
### E12 (question 2.1, wave 2)
Claim: <one sentence>
Quote: "<the words on the page that support it>", or: summary
Source: <title>, <url>, published <date or "undated">, opened <date>
Type: primary | independent | discussion | seller | repeat of <original>
```

Record a quote only if you saw the page text itself. If a tool summarised the page, write "summary", even if the tool put words in quotation marks, and do not quote it in the draft.

## resources.md

```
| Resource | Kind | Level | Good for | Read |
|---|---|---|---|---|
| [title](url) | guide, paper, video, discussion, course | newcomer, working, expert | <one line> | yes, or not read: <why> |
```

## draft.md

```
# <Topic>
<The answer in two to four sentences.>

## The idea in one example          (the primer)
## What it is not                   (anchors: same, different)
## <One section per main branch>
## What it is used for
## What confuses people
## Where it breaks, and where sources disagree
## Recommendation                   (only to decide)
## Test yourself                    (only to learn; answers underneath)
## Where to read more               (the best of resources.md)
## Still open                       (stuck and parked branches, with reasons)
## How this ran                     (final tree, wave counts, stop rule, queries, who reviewed)
```

Leave out a section with nothing to say.
