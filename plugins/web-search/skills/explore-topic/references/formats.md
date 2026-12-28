# File formats

## board.md

```
# <Topic>
Purpose: <learn | decide | produce>: <one line>
Depth: standard (3 rounds after steering)
Round: 0
Perspectives: <two or three>, skeptic
Steered: no

| # | Question | Kind | Must answer | State | Answer so far | Last changed |
|---|---|---|---|---|---|---|
| 1 | ... | fact | yes | open | ... | round 0 |

## Parked
- <question> (raised by E12)

## Log
- Round 1: <what changed, or "nothing changed">
```

- Kind: `fact`, `concept`, `judgement` or `forecast`.
- State: `open`, `partly`, `disputed`, `answered` or `unanswerable`.
- Must answer: blank until the steering stop.
- Last changed: the round in which the answer, not the wording, last changed. The Dry rule reads this column.

## searches.md

```
## Step <n>: <scout | basics | first pass | round 2>
| Question | Query | Opened | What it gave |
|---|---|---|---|
| <the question behind the search> | <exact query> | <pages read, linked> | <one line, or "nothing useful"> |
```

## evidence.md

```
### E12 (question 3, skeptic, round 2)
Claim: <one sentence>
Quote: "<the words on the page that support it>"
Source: <title>, <url>, published <date or "undated">, opened <date>
Type: primary | independent | seller | repeat of <original>
Measured or claimed: measured result | target | forecast | opinion
```

Copy quotes from the opened page. No quote, no entry.

## report.md

```
# <Topic>
<The answer in two to four sentences.>

## Answers
### <Question>
<Answer with links beside claims. **Inference:** for your own conclusions.>

## Where the evidence disagrees
## What you didn't ask but should know
## Recommendation            (only when the purpose is to decide)
<The call, and what would change it.>

## Test yourself            (only when the purpose is to learn)
<Three questions, answers underneath.>

## Still open
<Unanswered questions and why. Parked questions worth a next run.>

## How this ran
<The searches.md tables. Rounds, stop rule, date, who reviewed, any stop answered without the user.>
```

Leave out a section with nothing to say.
