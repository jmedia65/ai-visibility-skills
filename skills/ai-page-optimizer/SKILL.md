---
name: ai-page-optimizer
description: "Improve one web page of a local or regulated service business (service, home, location or about page) so Google, AI search tools and customers understand and pick it. Follows Google's own guidance, not AI tricks: checks that the page can be indexed and reached by AI search bots, the title and meta description, an opening that says who, what and where, specifics only this business can give, how pricing works, proof, the next step, internal links and structured data. Gives the top 5 changes, drop-in rewrites in the brand's voice, answers to real customer questions, and a corrected JSON-LD block (applied for you when run in the site's own code). Use when someone asks to optimize, improve, rewrite or fix a page for AI search, AEO, GEO, ChatGPT or Google, asks why a page isn't cited or ranking, or wants a service page reviewed. Not for a whole-site audit (use ai-visibility-audit), planning new content (use ai-content-plan), crawler access only (use ai-bot-access-check) or a Google Business Profile (use gbp-audit)."
license: MIT
compatibility: "Needs network access to read the page, or the page's file or text. The bundled scripts need Python 3.9+ (standard library only, no installs). Web search, if available, enables the optional comparison with competitor pages."
metadata:
  author: Max Braglia
  homepage: https://maxbraglia.com
  repository: https://github.com/jmedia65/ai-visibility-skills
---

# AI page optimizer

Reviews one page and hands the owner the changes that make it the clearest, most specific answer for the customers it's meant for, with the rewritten text ready to paste.

**Google's advice, not tricks.** Google says there's no special way to write for its AI features: they reward the same helpful, specific, people-first pages its search does (`references/page-rules.md`). So this skill never chops pages into chunks, stuffs keywords, adds AI-only files or invents facts. It makes the page better for the people reading it, using what only this business knows.

## Ground rules

- **Evidence or "not checked".** Every finding quotes the page, a status code or a script output line. Never describe a page you didn't load.
- **Never invent facts.** Rewrites use only facts from the page, the rest of the site, `profile.md` or the user. Prices, years, credentials, guarantees, numbers of jobs or customers: if you don't have it, write `[confirm]` or ask it as a question for the owner. Never invent authors, reviews or experience.
- **Keep what must stay.** Never remove or weaken disclaimers, disclosures, license numbers or legally required wording. In regulated industries (legal, medical, financial, insurance), flag claims, testimonials and outcome statements for the owner's review. No legal or professional advice.
- **Write for people, in the business's voice.** Plain English, the tone from `profile.md` or the page itself. No hype, no promises of rankings, citations or traffic.
- **One page, done well.** Don't propose mass-producing pages: Google treats that as spam. Suggest a new page only when a service clearly deserves its own.
- **Stay in bounds.** Read the page and the site's own pages. Competitor pages: at most two, found with web search, read once, never copied. No logins, no paid services unless the user has connected one and asks you to use it. Don't edit files unless the user agrees after seeing the changes.

## Workflow

The scripts live in `scripts/` next to this file. Use this skill's own directory to build their paths.

### Step 0: Set up the business folder

Read `references/business-folder.md`, then find or create this business's folder, read `profile.md` if it exists, and create this run's folder, `<business folder>/runs/<YYYY-MM-DD>-ai-page-optimizer/`. Below it is called `<run>`.

```bash
mkdir -p <business folder>/runs/<YYYY-MM-DD>-ai-page-optimizer
```

All output goes in `<run>`, unless the user or task names a different place.

### Step 1: Read the page, then ask once

The user must name one page: a URL, a file in the site's code, or pasted text. If they named a whole site, ask which page matters most (usually the main service page) and stop.

For a URL, run both scripts straight away:

```bash
python3 <skill-dir>/scripts/scan_site.py <homepage> --urls <page-url> --json <run>/page.json
python3 <skill-dir>/scripts/check_ai_access.py <homepage> --inner <page-url> --json <run>/access.json
```

Then read the page's full text with your own fetch tool. For a file or pasted text, read it directly, and run the scripts on the live URL too if there is one.

From the page, guess what it should win: the service and the town, or the question it answers. Then ask **one short round**, leaving out anything the user or `profile.md` already answered:

> I've read [page]. Before I suggest changes:
> 1. This page should win: **[service] in [town]**. Right?
> 2. What do customers ask most about this service? Three to five questions, in their words. (This is the most useful thing you can give me.)
> 3. Optional: a screenshot of Search Console's Performance report filtered to this page, showing the searches that lead to it.
> 4. Optional: anything I should know, such as wording you must keep, or claims you can't make.

Wait for the answer. In a non-interactive run, use your guesses and mark what you assumed.

### Step 2: Run the checks

Read `references/page-rules.md` and `references/checklist.md`, and work through the checklist in order. Read `references/access-results.md` for the crawler results and `references/structured-data.md` for D1. Mark every item **OK**, **Fix**, **Needs the owner** or **Not checked**, with its evidence. Count "X of Y essentials in place", where Y counts only the essentials you could check.

If web search is available, look at one or two pages from other businesses for the same service and town (S5). Note what they cover that this page doesn't. Label it an approximation, and never copy their wording.

### Step 3: Rank the changes and write the rewrites

Pick the top 5 changes using the order in the checklist. Then read `references/report-template.md` and write only the rewrites the findings call for: title and meta description, opening, missing sections, a visible questions block, and the corrected structured data. Every fact in a rewrite must come from the page, the site, `profile.md` or the user; everything else is `[confirm]` or goes in "Questions for the owner".

Write section rewrites, not a whole new page. If the user asks for a full rewrite, write it as a separate file, `<run>/page-draft.md`, keep every required disclaimer, and mark every new fact `[confirm]`.

### Step 4: Save, and offer to apply

Save the report as `<run>/PAGE-<page-slug>-<YYYY-MM-DD>.md`. If an earlier review of the same page exists, add the comparison section. Update `profile.md` with anything the user confirmed (services, customer questions in the notes, voice).

If you're working inside the site's own code and the page's file is there, offer to apply the changes: show the exact edits first, and change the file only after the user agrees. Never touch other files without asking.

Give a short chat summary: the essentials count, the top 5 changes in one line each, and the report's path.

Before saving, check that every finding has evidence, every rewrite uses only confirmed facts, required wording is kept, the structured data uses a current type and matches the visible page, and the report, `page.json` and `access.json` are in `<run>`.

If other skills from the AI Visibility Skills pack are available to you, end with one line suggesting the next useful one: `ai-bot-access-check` if bots were blocked, `ai-content-plan` for what to write next, `gbp-audit` for the Business Profile. Suggest only; never run another skill yourself.

An example of a finished report, for a fictional business, is in `examples/sample-report.md`.

## What this skill doesn't do

It doesn't audit the whole site, plan new content, track rankings, or measure whether AI tools cite the page (Google warns against tools that promise that). It says so in the report's "What this review can't see" section.
