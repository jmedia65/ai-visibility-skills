# Report template

Save as `PAGE-<page-slug>-<YYYY-MM-DD>.md` in this run's folder, `<business folder>/runs/<YYYY-MM-DD>-ai-page-optimizer/`. The slug is the page's path in lowercase words joined by hyphens (e.g. `PAGE-services-drain-cleaning-2026-12-02.md`; the homepage is `PAGE-home-...`). See `business-folder.md`.

Writing rules:

- Plain English. Explain a term the first time, in one line.
- Every finding names its source: a quote from the page, a status code, a script output line, a search.
- Drafts use only confirmed facts, in the business's voice. Unknowns are `[confirm]` or a question for the owner.
- Write for people. Google says there's no special way to write for AI: make the page the clearest, most specific answer for its customers.

```markdown
# Page review: [page title or path]

[YYYY-MM-DD] · Page: [URL or file] · Goal: [the service and town, or question, this page should win] · Guidance checked against Google's documentation on [date from page-rules.md]

## Summary

[Three sentences: what the page does well, the biggest gap, the quickest win.]

**[X] of [Y] essentials in place** ([Z] not checked: [which, and why]).

## Top 5 changes

| # | Change | Why it matters | Who | Time |
|---|--------|----------------|-----|------|
| 1 | | | [Owner / web person] | |

[One short paragraph per change: what to do, where on the page, and the finding IDs it comes from.]

## Title and description

| | Now | Suggested |
|---|---|---|
| Title | [current] | [draft] |
| Meta description | [current, or "none"] | [draft] |

## Ready-to-use rewrites

[Only the sections the findings call for. Each with a one-line note on where it goes.]

### Opening (replaces the first paragraph)

> [draft]

### [New or expanded section, e.g. "How drain cleaning works", "What it costs"]

> [draft, with [confirm] for any fact you don't have]

### Questions customers ask

**[Question]**
[Answer from confirmed facts, or [confirm]]

### Questions for the owner

[The specifics only the owner can give, which would make the page stronger: e.g. "What do you charge for a call-out, or how do you price a job?", "How many drain jobs do you do a month?"]

## Structured data

[One line on what's there now and what's wrong, then the complete corrected block. Say which page it belongs on and how to check it after publishing.]

    [JSON-LD block]

## Links to add

- [From page] → [this page], anchor text "[text]"
- [This page] → [related page], anchor text "[text]"

## Findings

[One line per check ID, grouped as in the checklist: status, what you saw, the source. Include OK items briefly.]

## Compared with other pages for "[service] in [town]"

[Only if you read competitor pages. Approximation: pages web search surfaced on [date]. What they cover that this page doesn't, in your own words. Never their text.]

## What this review can't see

- [Anything marked "not checked", with the reason.]
- How the page performs: Search Console's Performance report, filtered to this page, shows the searches that lead to it.
- Whether AI tools cite the page. No tool can see that reliably; Google warns against tools that promise ranking success.
```

## Comparison with an earlier review

If an earlier `PAGE-<same slug>-*.md` exists (in the latest earlier `runs/*-ai-page-optimizer/` folder), add after the Summary:

```markdown
### Change since [previous date]

| | Before | Now |
|---|---|---|
| Essentials in place | | |
```

Then one line on which changes were made and which are still open.
