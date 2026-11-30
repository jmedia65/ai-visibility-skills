# Report template

Save as `GBP-AUDIT-<business-name>-<YYYY-MM-DD>.md` in this run's folder, `<business folder>/runs/<YYYY-MM-DD>-gbp-audit/` (e.g. `GBP-AUDIT-oakline-plumbing-2026-12-02.md`). See `business-folder.md`.

Writing rules:

- Plain English. Explain a term the first time, in one line.
- Every finding names its source: the profile link, screenshot A-E, pasted text, a website URL, a search.
- Owner-facing and practical. The owner should be able to fix the top items in one sitting.
- Drafts use only confirmed facts. Unknowns are `[confirm]`.

```markdown
# Google Business Profile audit: [Business name]

[YYYY-MM-DD] · Profile: [link, or "from screenshots" / "from pasted details"] · Website: [URL] · Rules checked against Google's help pages on [date from google-rules.md]

## Summary

[Three sentences: the state of the profile, the biggest problem, the quickest win.]

**[X] of [Y] essentials in place** ([Z] not checked: [which, and why]). Use this to compare future audits.

## Top 5 fixes

| # | Fix | Why it matters | Who | Time |
|---|-----|----------------|-----|------|
| 1 | [e.g. "Remove 'Best Plumber Riverside' from the business name"] | [one line] | Owner | 5 minutes |

[Then one short paragraph per fix: what to change, where (e.g. "Edit profile → business name"), and the finding IDs it comes from.]

## You vs local competitors

[From the local results for "[service] in [town]", seen once on [date]. Results vary by searcher, place and time.]

| Business | Primary category | Rating | Reviews |
|---|---|---|---|
| **[This business]** | | | |
| [Competitor 1] | | | |

[One or two lines on the gap.]

## Findings

### 1. Guideline risks
[One row or bullet per check ID: status, what you saw, the source. Include OK items briefly.]

### 2. Categories
### 3. Contact and hours
### 4. Content
### 5. Reviews
### 6. How people find you
[Only with screenshot E. Otherwise: "Needs the owner: send a screenshot of Performance → searches."]

## Ready-to-use drafts

[Only the drafts the findings call for.]

### Description ([N] of 750 characters)

> [draft]

### Categories

- **Primary:** [category]: [evidence]
- **Additional:** [category]: [evidence]

### Services

- [Group]: [service], [service]

### Post ideas for the next 30 days

1. **[Update / Offer / Event]:** [one-line idea, using facts you saw]

### Review request (send to every customer, not only happy ones)

> [Short message with [your review link]]

Get your review link: on your Business Profile, **Read reviews** → **Get more reviews** → **Copy**. Offering anything in return for a review breaks Google's rules. If your industry restricts reviews or testimonials, check those rules first.

### Reply templates

- **Positive:** > [draft]
- **Mixed:** > [draft]
- **Negative:** > [draft: thank, acknowledge, take it offline, no private details]

## Found on the website along the way

[Optional. Only if the website check turned up problems a customer clicking through from the profile would hit: a broken booking link, placeholder text, an old business name, wrong hours. One line each, with the URL. Leave the section out if there's nothing.]

## What this audit can't see

- [Owner-only items that weren't sent, with the screen to check: e.g. "Additional categories: Edit profile".]
- Local results vary by searcher, place and time; the competitor table is one snapshot.
- Google says Business Profiles can help a business be visible in its AI responses, but not how, so this audit follows Google's published rules rather than guessing what its AI favors.
- [Anything marked "not checked", with the reason.]
- Also worth checking yourself: your Apple Maps and Bing listings should match this profile.

## Next audit

Run it again in 30-60 days, after the fixes: "Audit the Google Business Profile for [business] and compare with [this report's filename]".
```

## Comparison with an earlier audit

If an earlier `GBP-AUDIT-*.md` exists (in the latest earlier `runs/*-gbp-audit/` folder), add this after the Summary:

```markdown
### Change since [previous date]

| | Before | Now |
|---|---|---|
| Essentials in place | | |
| Reviews (rating) | | |
| Reviews in last 90 days | | |
| Replies to the 10 newest | | |
```

Then one line on which fixes were done and which are still open.
