---
name: ai-content-plan
description: "Plan what a local or regulated service business should publish or improve next, from its own evidence instead of generic topic lists: customers' real questions, Google Search Console data (optional but recommended, read from its CSV export), the pages it already has, and earlier audits. Decides for each topic whether to update a page, merge pages, add a section, write a new service page or article, or skip it, and fits the result to what the team can publish. Gives a 90-day plan with a short brief per piece (angle, outline, facts the owner must supply, links, newsletter and social reuse), a living content-plan.md, and a list of ideas not to pursue, such as near-identical town pages that Google calls doorway abuse. Use when someone asks what to write next, for a content plan or calendar, which topics or pages to prioritize, or for blog, newsletter or social ideas grounded in their business. Not for improving one existing page (use ai-page-optimizer) or a full AI visibility audit (use ai-visibility-audit)."
license: MIT
compatibility: "Works from the website and the owner's answers alone. The bundled scripts need Python 3.9+ (standard library only, no installs). A Search Console CSV export makes the plan much stronger; web search, if available, enables the optional look at competitor topics."
metadata:
  author: Max Braglia
  homepage: https://maxbraglia.com
  repository: https://github.com/jmedia65/ai-visibility-skills
---

# AI content plan

Builds a short, realistic content plan from the business's own evidence: what customers ask, what people already search for, and what the site already has. Every piece answers a real question with something only this business can say.

**The plan is the product, and less is more.** A few strong pieces the team actually publishes beat a long calendar nobody follows. Google's guidance (`references/content-rules.md`) rewards helpful, specific, people-first content and treats mass-produced or near-duplicate pages as spam, so this skill plans updates before new pages, and never volume for its own sake.

## Ground rules

- **Evidence for every item.** Each planned piece names its evidence: a customer question, Search Console numbers with their period, an audit finding, or a gap on the site. No evidence, no item.
- **Never invent facts.** Briefs list the facts the owner must supply as questions: prices, timescales, numbers of jobs, guarantees, credentials, stories. Never fill them in.
- **No doorway or scaled pages.** Never plan near-identical pages for many towns, or many thin pages for search engines. Never set word counts, and never suggest changing a page's date without real changes.
- **Only what the business offers.** A search for a service the business doesn't offer, or a town it doesn't serve, is a question for the owner, not an opportunity.
- **Regulated industries.** In legal, medical, financial or insurance businesses, mark every piece for compliance review before publishing, and keep to topics the business may discuss. No legal or professional advice.
- **Plain English, the business's voice.** No hype, no promises of rankings, citations or traffic.
- **Stay in bounds.** Read the site's own pages and the files the user gives you. Competitor sites: at most two, read with web search, never copied. No logins, no paid services unless the user has connected one and asks you to use it.

## Workflow

The scripts live in `scripts/` next to this file. Use this skill's own directory to build their paths.

### Step 0: Set up the business folder

Read `references/business-folder.md`, then find or create this business's folder, read `profile.md` and any existing `content-plan.md`, and create this run's folder, `<business folder>/runs/<YYYY-MM-DD>-ai-content-plan/`. Below it is called `<run>`.

```bash
mkdir -p <business folder>/runs/<YYYY-MM-DD>-ai-content-plan
```

Also look for earlier runs in `runs/`: the audit, page optimizer and GBP audit reports hold useful evidence.

### Step 1: Ask once

You need the website. Take what the user and `profile.md` already gave you, then ask **one short round** for the rest:

> To plan what to publish next, send what you can:
>
> 1. **The 5-10 questions customers ask you most**, in their words. This is the most useful input.
> 2. **Search Console data** (recommended). In Search Console, open **Performance**, set the date range (3 months is a good start), click **Export** → **Download CSV**, and send the zip, or the `Queries.csv`, `Pages.csv` and `Filters.csv` files from inside it. If you also see the **Generative AI performance report**, export that too. A screenshot of the Queries table works if you can't export.
> 3. **What you publish and how often:** blog, newsletter, social, and roughly how many pieces a month you can manage.
> 4. Optional: topics to avoid, or rules you must follow (for example compliance).

Wait for the answer. In a non-interactive run, use what you have, assume 2 pieces a month, and say what you assumed.

### Step 2: Gather the evidence

1. **The site:**

   ```bash
   python3 <skill-dir>/scripts/scan_site.py <website> --max-pages 40 --json <run>/site.json
   ```

   It lists the site's pages by type from the sitemap and links, and reads up to 40 in detail. Reuse a `site.json` from an earlier run if it's less than about 30 days old.
2. **Search Console**, if the user sent an export:

   ```bash
   python3 <skill-dir>/scripts/gsc_summary.py <zip, folder or Queries.csv> --brand <a word from the business name> --json <run>/search-console.json
   ```

   Pass `--brand` once for each distinctive word in the business's name, so searches for the business itself are counted separately. Copy the export files into `<run>` too. For a screenshot, read the table yourself and say the numbers came from a screenshot. For the Generative AI performance report, read the export or screenshot directly: list pages with AI impressions.
3. **Competitors** (optional, only with web search): look at what one or two competitors' sites cover for the same services. Note topics, never wording. Label it an approximation.

### Step 3: Build the plan

Read `references/content-rules.md` and `references/planning-method.md`, and follow the method: collect the evidence, decide what each topic becomes, rank and size the plan to the team's capacity over 90 days, then write a brief per item.

### Step 4: Save

Read `references/report-template.md`. Save the report as `<run>/CONTENT-PLAN-<business-name>-<YYYY-MM-DD>.md`, and create or update `<business folder>/content-plan.md`, keeping the owner's status notes. Update `profile.md` with the customer questions (in the notes), the channels and the capacity the user confirmed.

Give a short chat summary: the three most important pieces and why, the first thing to do this week, and the report's path.

Before saving, check that every item has evidence, no brief contains an invented fact or a word count, there are no near-identical town pages, regulated pieces are marked for review, and the files are in `<run>` and the business folder.

If other skills from the AI Visibility Skills pack are available to you, end with one line suggesting `ai-page-optimizer` for the first page to update. Suggest only; never run another skill yourself.

An example of a finished report, for a fictional business, is in `examples/sample-report.md`.

## What this skill doesn't do

It doesn't write the finished pieces, track rankings, or measure whether AI tools cite the site. It plans and briefs; writing and publishing stay with the owner or their writer.
