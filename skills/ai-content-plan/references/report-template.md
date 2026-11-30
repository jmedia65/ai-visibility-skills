# Report template

Two files:

1. **The report**, `CONTENT-PLAN-<business-name>-<YYYY-MM-DD>.md` in this run's folder, `<business folder>/runs/<YYYY-MM-DD>-ai-content-plan/`. The full reasoning and briefs. See `business-folder.md`.
2. **The living plan**, `content-plan.md` in the business folder itself: just the plan table and status, which the owner keeps up to date and the next run reads.

Writing rules: plain English, every item has its evidence, no invented facts, no word counts.

## The report

```markdown
# Content plan: [Business name]

[YYYY-MM-DD] · Website: [URL] · Search Console: [period from the export, or "screenshot", or "not provided"] · Capacity: [N pieces a month] · Guidance checked against Google's documentation on [date from content-rules.md]

## Summary

[Three sentences: where the content stands, the biggest opportunity, and what to do first.]

## What the evidence says

- **What's working:** [top pages and searches, with numbers and the period]
- **Almost there:** [searches at positions 5-20 worth pushing, and the page that ranks for each]
- **What people ask:** [the customers' questions, plus question and price searches]
- **Gaps:** [services or questions with no page]
- **Who finds you:** [share of impressions and clicks for the business's own name, if known]
- **AI features:** [pages with AI Overview or AI Mode impressions, if the report was exported]

## The 90-day plan

| # | Month | Piece | Type | Answers | Evidence | Supports | Effort | Owner input |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | [working title] | [Update / New service page / Section / Article / Newsletter / Social / Merge] | [question] | [source in a few words] | [service page] | [S/M/L] | [yes: what / no] |

## Briefs

### 1. [Working title]

- **Type and place:** [...]
- **Answers:** [question] · **Evidence:** [...]
- **Angle:** [what only this business can say]
- **Outline:** [3-6 headings]
- **Owner must supply:** [questions]
- **Links:** [from → to, with anchor text]
- **Next step for the reader:** [call to action]
- **Reuse:** Newsletter: [angle] · Social: [post 1] / [post 2]
- **Review:** [compliance review before publishing, if regulated]

## What to stop or fix

[Only if found: off-topic or copied articles, overlapping pages to merge, outdated pages. One line each with the URL.]

## Not recommended

[Topics left out, each with the reason: no evidence, a service the business doesn't offer, a town-page idea that would be doorway pages, volume for its own sake.]

## Questions for the owner

[What would unlock or improve the plan: e.g. "Do you serve Maple Grove regularly, and is anything different about jobs there?", "What does a typical water heater replacement cost?"]

## What this plan can't see

- Search Console exports leave out rare and anonymized searches, and stop at 1,000 rows.
- [Anything not provided: Search Console, AI report, customer questions.]
- Rankings and AI answers change; re-run the plan every quarter with a fresh export.
```

## The living plan (`content-plan.md`)

```markdown
# Content plan: [Business name]

Last updated: [YYYY-MM-DD] · Full reasoning: runs/[YYYY-MM-DD]-ai-content-plan/[report filename]

| # | Month | Piece | Type | Status | Published URL |
|---|---|---|---|---|---|
| 1 | 1 | [working title] | [type] | Planned | |
```

If `content-plan.md` already exists, keep the owner's status and URL entries, mark finished items "Done", carry unfinished ones forward, and add the new items below them. Never delete the owner's notes.
