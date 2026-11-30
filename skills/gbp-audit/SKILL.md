---
name: gbp-audit
description: "Audit a business's Google Business Profile (its Google Maps listing) and fix what holds it back in local search. Checks guideline risks such as keywords in the name, the primary category, hours, phone and website link against the website, the description, services, photos, posts, and reviews (count, recency, owner replies) compared with the top local competitors. Works from the profile link, a few screenshots or pasted details, with no paid tools, API keys or logins. Gives an essentials checklist, the five next fixes and ready-to-paste drafts: description, categories, services, posts, a review request and reply templates. Use when someone asks to audit, optimize or fix a Google Business Profile or Google Maps listing, asks why they don't show up on Google Maps or in the local map results, or wants to compare their profile and reviews with local competitors. Not for a full AI visibility audit of the website (use ai-visibility-audit) or a crawler access check (use ai-bot-access-check)."
license: MIT
compatibility: "Works with screenshots or pasted details alone. A browser tool lets it read the profile link and the local results itself; web search helps find duplicates. The bundled site scan needs Python 3.9+ (standard library only)."
metadata:
  author: Max Braglia
  homepage: https://maxbraglia.com
  repository: https://github.com/jmedia65/ai-visibility-skills
---

# Google Business Profile audit

Audits a business's Google Business Profile and hands the owner a short list of fixes plus drafts they can paste straight into the profile.

**The fixes and drafts are the product.** The owner should come away knowing what's wrong or missing, what to change first, and with the text ready to use. Most profile fixes take minutes.

## Ground rules

- **Evidence or "not checked".** Every finding cites what you saw: the profile link, a screenshot, the user's pasted text, a website URL with a quote, or a search result. If you couldn't see something, mark it "needs the owner" (owner-only data) or "not checked" (anything else), with the reason. Never guess a field.
- **Google's rules, not folklore.** State a Google rule only if it's in `references/google-rules.md` or on a Google page you just read. Google says Business Profiles can help a business be visible in its AI responses, but not how, so never promise that a specific change puts the business in AI answers (see that file).
- **Never invent business facts.** Drafts use only facts from the profile, the website or the user. Anything missing becomes a `[confirm]` placeholder: services, years in business, licenses, prices, awards.
- **Plain English.** Explain a term in one line the first time (e.g., "primary category (the main label Google uses to decide which searches you appear in)"). No promises of rankings or calls.
- **Stay in bounds.** With a browser, read the profile link the user gave you once, and do at most two Google searches for the local results, not signed in. No logins, no automated scraping of Google Maps or search results (no data endpoints, no bulk lookups, no opening every competitor), no solving CAPTCHAs. No paid services unless the user has connected one and asks you to use it. No legal or professional advice: if an industry restricts reviews or testimonials, tell the owner to check their own rules.

## Workflow

The site scan script lives in `scripts/` next to this file. Use this skill's own directory to build its path.

### Step 0: Set up the business folder

Read `references/business-folder.md`, then:

1. Find this business's folder in the working folder, or create one (named after the business, or the domain until the name is confirmed).
2. Read `profile.md` if it exists: the GBP link, competitors, services and town may already be there.
3. Create this run's folder, `<business folder>/runs/<YYYY-MM-DD>-gbp-audit/`. Below it is called `<run>`.

```bash
mkdir -p <business folder>/runs/<YYYY-MM-DD>-gbp-audit
```

All output goes in `<run>`, never loose in the working folder, unless the user or task names a different place.

### Step 1: Ask once for the inputs

You need the business name and town (or the profile link) and the website. Take what the user and `profile.md` already gave you, then ask **one short round** for the rest. Don't ask for anything the profile already holds as confirmed.

> To audit the Google Business Profile, send whatever is easiest. Screenshots are fine, and you don't need to log in to anything:
>
> 1. **The profile link.** Search the business name on Google, click **Share** on the business panel and paste the link (it starts with `share.google/`). A Google Maps link (`maps.app.goo.gl/...`) works too. [Only if you have a browser tool. Otherwise ask for screenshot A instead.]
> 2. **Screenshots anyone can take:**
>    - **A.** The business panel as customers see it: search the business name on Google.
>    - **B.** Its reviews sorted by **Newest**, so the dates and your replies show.
>    - **C.** Google's results for "[main service] in [town]", showing the map and the top businesses.
> 3. **If you manage the profile** (optional, the most useful extras): open it from business.google.com.
>    - **D.** The **Edit profile** screen, showing the name, categories and description.
>    - **E.** **Performance**, showing the searches people used to find you.
> 4. 1-3 competitors you watch, if any.
>
> Or paste the details as text: name, categories, hours, phone, website link, description, rating and review count.

If you can read the link yourself, A and B are optional. With a browser, you may take C yourself: one search, not signed in. Wait for the answer before Step 2. In a non-interactive run, use what you have and mark the rest "not checked".

### Step 2: Gather the facts

Read `references/checklist.md`. It lists every check, where its evidence comes from, and how to read it.

1. **The profile.** Read the link once, or read the screenshots and pasted text. Write down every field you can see, exactly as shown, before judging anything. Note the source of each field (link, screenshot A, pasted text).
2. **The website.** If the latest earlier `runs/*-ai-visibility-audit/` or `runs/*-gbp-audit/` folder has a `site.json` less than about 30 days old, reuse it and say so. Otherwise run:

   ```bash
   python3 <skill-dir>/scripts/scan_site.py <website> --max-pages 15 --json <run>/site.json
   ```

   Load the profile's website link and any booking link once, as a browser would, and note the status code and final address.
3. **Competitors.** Use the user's list, the profile's saved competitors, or the top 3 businesses in screenshot C (or your one search). For each, note what the local results show: name, rating, review count, primary category. Label it "seen once": local results vary by searcher, place and time.

If `python3` isn't available, read the website's homepage, contact page and one service page with your own fetch tool instead.

### Step 3: Run the checks

Work through `references/checklist.md` in order. Mark every item **OK**, **Fix**, **Needs the owner** or **Not checked**, with its evidence. Then count the essentials: "X of Y essentials in place", where Y counts only the essentials you could check. Name how many weren't checked.

### Step 4: Rank the fixes

Choose the top 5 fixes in this order: guideline risks that can get the profile suspended first, then wrong facts customers rely on (hours, phone, website link), then the primary category, then reviews, then content. Each fix says what to change, where (the profile screen), who usually does it, and how long it takes.

### Step 5: Write the drafts

Read `references/report-template.md`. Write only the drafts the findings call for, in the business's voice (from `profile.md`, or the website's tone):

- **Description:** at most 750 characters, no links, no prices or promotions. Who, where, what, for whom, then what makes them different. Count the characters and state the count.
- **Categories:** a primary category and any additional ones, each with its evidence (the main service on the website, competitors' primary categories). Use names as they appear in Google's list where you've seen them; otherwise say "pick the closest match in Google's list".
- **Services:** taken from the website's service pages, grouped, without prices unless the website states them.
- **4 post ideas** for the next 30 days, using facts you saw. No content about regulated products.
- **Review request:** a short message for all customers, never only happy ones, with the review link placeholder and where to get it.
- **3 reply templates:** positive, mixed and negative. Short, conversational, not promotional, never revealing private details.

### Step 6: Save the report and the profile

Save the report as `<run>/GBP-AUDIT-<business-name>-<YYYY-MM-DD>.md` (the business name in lowercase words joined by hyphens). If an earlier `GBP-AUDIT-*.md` exists in `runs/*-gbp-audit/`, add the comparison section from the template.

Update `profile.md`: the GBP link, the primary category you saw, the competitors, and anything the user confirmed. Then give a short chat summary: the essentials count, the top 5 fixes in one line each, and the report's path.

Before saving, check that every finding has its source, the description draft is 750 characters or fewer with no links or prices, every unknown fact is `[confirm]`, the competitor data is labeled "seen once", and the report and `site.json` are in `<run>`.

If other skills from the AI Visibility Skills pack are available to you, end the chat summary with one line suggesting the full audit (`ai-visibility-audit`) for the website side. Suggest only; never run another skill yourself.

An example of a finished report, for a fictional business, is in `examples/sample-report.md`.

## What this skill doesn't do

It doesn't log in to or change the profile, track map rankings over time, collect all of a business's reviews, read competitors' full profiles, or give legal advice on reviews and testimonials. It says so in the report's "What this audit can't see" section.
