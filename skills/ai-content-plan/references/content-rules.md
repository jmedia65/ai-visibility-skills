# What Google says about content, and the lines a plan must not cross

Checked against Google's own documentation on **2026-11-30**. If this date is more than about six months old, re-check the linked pages. Never state a Google rule that isn't on this page or on a Google page you just read.

## What to aim for

Sources: https://developers.google.com/search/docs/fundamentals/creating-helpful-content and https://developers.google.com/search/docs/fundamentals/ai-optimization-guide

- **People-first, non-commodity content.** Google's generative AI features rest on its core ranking and reward "non-commodity content that's helpful, reliable, and people-first". Commodity content is "often based on common knowledge". A local business's non-commodity material is what only it knows: how it does the work, what things cost there, what goes wrong, what customers in its area ask.
- **Substantial value.** Google asks: "Does the content provide substantial value when compared to other pages in search results?" A planned piece should have a reason to exist that a generic article doesn't.
- **No special AI format.** Google says there's no special way to write for its AI features, no need to break content into small chunks, and "There's no ideal page length".
- **No word counts.** Google: "Are you writing to a particular word count because you've heard or read that Google has a preferred word count? (No, we don't.)" Never set a word count in a brief.
- **Who's behind it.** Make it clear who wrote or reviewed a piece, with real names and real qualifications only.

## Lines a plan must not cross

Source: https://developers.google.com/search/docs/essentials/spam-policies

- **Doorway pages.** Google calls it doorway abuse to have "multiple domain names or pages targeted at specific regions or cities that funnel users to one page". Never plan a page per town that only swaps the town name. A page for a place is fine only when the business has something genuinely specific to say there (a real office, local regulations, jobs done there, different services or prices), and only for places it really serves.
- **Scaled content.** Google calls it scaled content abuse when "many pages are generated for the primary purpose of manipulating search rankings", including "Using generative AI tools or other similar tools to generate many pages without adding value for users". Plan a few useful pieces, not volume.
- **Town lists.** Google's keyword stuffing examples include "Blocks of text that list cities and regions that a web page is trying to rank for". Service areas belong in a plain sentence or list for customers, not repeated for search engines.

## Updating instead of adding

Sources: https://developers.google.com/search/docs/fundamentals/creating-helpful-content, https://developers.google.com/search/docs/appearance/publication-dates and https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls

- **Real updates only.** Google asks: "Are you changing the date of pages to make them seem fresh when the content has not substantially changed?" A refresh in the plan must change the substance. Then label the date "Last updated".
- **Volume doesn't make a site fresh.** Google: adding or removing lots of content to seem "fresh" won't help rankings.
- **Overlapping pages.** For duplicate or very similar pages, Google describes consolidating them (a redirect, or a canonical tag pointing to the main page). Plan a merge when two pages compete for the same question.

## Search Console facts used by this skill

Sources: https://support.google.com/webmasters/answer/7576553, https://support.google.com/webmasters/answer/17010575 and https://support.google.com/webmasters/answer/16984139

- The Performance report shows **Clicks**, **Impressions**, **CTR** (clicks divided by impressions) and **Average position** (the average position of the site's topmost result), by **Queries**, **Pages**, **Countries**, **Devices**, **Search appearance** and **Dates**.
- Tables show at most **1,000 rows**. The CSV export from **Export → Download CSV** is a zip with `Queries.csv`, `Pages.csv`, `Filters.csv` and other files; the Queries table also stops at 1,000 rows. (Export format checked against a real export on 2026-11-30.)
- The **Generative AI performance report** shows impressions from AI Overviews and AI Mode by page, country, device and date. Google rolled it out to all sites by 2026-08-31; it may not appear for a site with too few AI impressions. It can be exported too.
