---
name: consulting-digest
description: Scan what McKinsey, BCG, Bain, Deloitte, PwC, EY, KPMG and Accenture have published, or build a validated pitch on one topic from their research, as a consulting-style brief. Use on "consulting research digest", "monthly firm scan", "what are the consultancies saying about X", or "build the case for X from consulting research". Not for open-ended research where the sources are unknown.
---

# Consulting digest

## Mode

- **Scan** (default, no topic given): what is new across the firms. Window: last 30 days.
- **Topic** (the user names a subject): what the firms say about it, pitched. Window: last 6 months.

The user may override the window or the firm list.

**Reader.** Read `~/.consulting-digest/profile.md` for audience and industry. If it is missing, ask once, in one question, and save the answer there. If nobody can answer, write for a general leadership team and say so under the headline.

**Previous issue.** In scan mode, read the newest `~/.consulting-digest/*-scan.md` if there is one. Report only what is new or has changed since it, and say which earlier findings were revised or contradicted. Save each finished digest there as `YYYY-MM-DD-scan.md` or `YYYY-MM-DD-<topic>.md`.

## 1. Capture

Read `references/sources.md` for how to reach each firm. Cover every firm in the list, or say which you could not.

- Scan: list each firm's releases in the window, then pick the 8 to 12 with the most consequence for the reader. Skip interviews, podcasts, marketing pages and undated pages.
- Topic: search each firm's domain, then open the best one or two items per firm.

Record for each item: firm, title, publication date, URL, type (survey, model, forecast, opinion), sample size, who was asked, field dates, and whether the text was complete or gated.

## 2. Validate

A claim goes in only if all of these hold:

1. **Opened.** You fetched the page it comes from in this run. Search snippets and third-party round-ups don't count.
2. **Quoted.** You can copy the sentence that carries the number. Ask the fetch tool for verbatim sentences.
3. **Based.** You know what the percentage is a percentage of. If a page is ambiguous, open the underlying report; if still unclear, say so or drop it.

Grade what survives:

- **A, independent support**: a non-vendor source (official statistics, academic work, a regulator) points the same way. Say if it covers only part of the claim.
- **B, firms agree**: two or more firms, separate samples. This is **not** independent proof, because they sell the services they write about.
- **C, one firm only**: usable with the firm's name attached, never as a fact about the market.

Look for an independent source for every number you would put in the headline or recommendation.

## 3. Rules for the writing

- **Link beside each claim**, not in a list at the end.
- **Fact apart from inference.** Findings state what a source reports. Your reading goes under "So what" or "Implications", marked as yours.
- **Targets apart from results.** Forecasts, projections, plans and intentions ("expect to", "by 2030") are labelled as such and never counted as outcomes.
- **Flag stale data.** Mark "(stale)" when the field work is more than 12 months old, or more than 6 for anything about AI. Use field dates, not publication date; say when they are not stated.
- **Counter-evidence is required.** Include what argues against the headline, or say what you searched for and did not find. Report contradictions; never average them. Say where a firm sells what it recommends.
- **Length.** The brief (everything above the appendix) is at most 600 words. Cut findings before cutting their support.

## 4. Output: a consulting brief

Answer first. Section titles and finding titles are full sentences that state the point, so reading only the bold lines gives the argument.

1. **Headline**: the answer in two sentences.
2. **Key findings**: 3 to 5 (topic) or 5 to 7 (scan). Each: a bold one-sentence claim, the evidence with link, sample and date, the grade, then **So what**.
3. **What argues against this**: counter-evidence and likely objections, with honest answers.
4. **Implications and recommendation**: topic mode gives one small, concrete next step with a measure of success. Scan mode gives up to three things to watch, act on or explore next, any of which can become the next topic run.
5. **Appendix**: evidence table (claim, quote, base, sample, field dates, grade, URL), then claims not used and why, and firms not covered.

For slides, hand the brief to the `hire-your-mck` skill if it is installed.
