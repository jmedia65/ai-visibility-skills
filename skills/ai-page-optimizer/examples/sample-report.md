# Page review: Drain cleaning

Sample report for a fictional business. 2026-11-30 · Page: https://oaklineplumbing.example/services/drain-cleaning/ · Goal: **drain cleaning in Riverside, CA** · Guidance checked against Google's documentation on 2026-11-30

> The owner confirmed the goal and gave the four questions customers ask most: how fast can you come, do you charge to come out, can you fix a drain that keeps clogging, and do you do sewer lines. Anything not confirmed by the site is marked `[confirm]`.

## Summary

The page's first sentence is good and specific: it names kitchen, bathroom and main sewer lines, drain snakes, hydro-jetting and camera inspection for lines that keep clogging. That is exactly the kind of detail only Oakline can give. The biggest problems are access and filler: ChatGPT's search bot is blocked from this page twice (by robots.txt and by the firewall), Claude's and Perplexity's search bots are blocked by the firewall, and one paragraph repeats 12 times. The quickest win is the firewall and robots.txt fix (minutes), then deleting the 11 duplicate paragraphs and adding a short questions block.

**1 of 10 essentials in place** (0 not checked).

## Top 5 changes

| # | Change | Why it matters | Who | Time |
|---|--------|----------------|-----|------|
| 1 | Let AI search bots in: remove the `OAI-SearchBot` `Disallow: /services/` rule and allow search bots in Cloudflare | ChatGPT, Claude and Perplexity search can't read this page now, so they can't cite it | Web person | 15 min |
| 2 | Fix the broken "Book online" link (404) and make the phone number tappable; settle which phone number is right | The page's only call to action leads to an error page | Web person + owner | 30 min |
| 3 | Delete the 11 repeated paragraphs; replace them with the opening, "how we fix it" and pricing sections below | Repeated text reads as filler to people and to Google | Owner / web person | 30 min |
| 4 | Add a visible "Questions customers ask" block that answers the four real questions | These are what customers ask; the page answers only one and a half of them now | Owner | 45 min |
| 5 | New title, meta description and H1 that say drain cleaning, Riverside, Oakline | The title has no town; the meta description just repeats the title | Web person | 10 min |

**1. AI search bot access (F2).** Two separate blocks. robots.txt has `User-agent: OAI-SearchBot` / `Disallow: /services/`, which keeps ChatGPT search off every service page. Separately, the live test got **HTTP 403** for `OAI-SearchBot`, `Claude-SearchBot` and `PerplexityBot` on this page and the homepage, while a normal browser, Googlebot and bingbot got HTTP 200. The `Server: cloudflare` header and the pattern (`ai_specific_block_likely`) point to a Cloudflare AI-bot setting. Training bots: `GPTBot` is blocked in robots.txt, which looks deliberate. Keep it if that's the choice; it doesn't affect AI search.
- **robots.txt:** delete these two lines:
  ```
  User-agent: OAI-SearchBot
  Disallow: /services/
  ```
  (OAI-SearchBot then falls under `User-agent: *` / `Allow: /`.) Keep the `GPTBot` block if you want no AI training.
- **Cloudflare:** Security > Settings, filter by Bot traffic, open **AI Crawler and Agent access policies**. Set **Search** and **Agent** to **Allow**; set **Training** to your choice. Then in **AI Crawl Control** > **Security** > **Crawlers**, set `OAI-SearchBot`, `ChatGPT-User`, `Claude-SearchBot`, `Claude-User`, `PerplexityBot`, `Perplexity-User` to **Allow**. Check **Bot Fight Mode** too: it can't make exceptions. Confirm under Security > Analytics > Events by searching for the bot names. (Menu names checked 2026-11-30; they change.)
- Limit: the test ran from this computer, not the vendors' IP addresses. A confirmed 403 is strong evidence, not proof.

**2. Next step (N1).** `https://oaklineplumbing.example/book-online/` returns **404**, and it's linked from every page ("Book online"). Either publish the booking page or point the link to `/contact/` or a `tel:` link. The phone appears only as plain text, `Call (555) 010-0100`, with no `tel:` link. **Also, two phone numbers:** the footer says (555) 010-0100, the contact page says "Call our office at (555) 010-0199". If both are real, label them (for example "24/7 line" and "office"); if not, use one everywhere, including the Business Profile.

**3. Filler (S2).** This paragraph appears **12 times** on the page, and also 12 times on the homepage and about page and 12 on the emergency page: "Our licensed plumbers have looked after homes and small businesses for over fifteen years. We arrive on time, explain the problem in plain words and clean up before we leave." Keep it once. It probably comes from a template or a page-builder block being duplicated, so fix it site-wide.

**4. Customer questions (S3, S4).** "Do you charge to come out?" has no answer anywhere on the site (no price, call-out fee or free-estimate wording found). "How fast can you come?" is answered only on the emergency page ("can usually be with you within two hours"). The drafts below answer what the site supports and mark the rest `[confirm]`.

**5. Title, description, opening (T1, T2, O1).** See below.

## Title and description

| | Now | Suggested |
|---|---|---|
| Title | Drain cleaning \| Oakline Plumbing | Drain Cleaning in Riverside, CA \| Oakline Plumbing |
| Meta description | Drain cleaning \| Oakline Plumbing (same as the title) | Slow or clogged drains in Riverside? Oakline Plumbing clears kitchen, bathroom and main sewer lines with snakes and hydro-jetting, and camera-inspects drains that keep clogging. Call (555) 010-0100. |
| H1 | Drain cleaning | Drain cleaning in Riverside, CA |

The homepage has the same problem: its meta description repeats its title. Worth fixing on every page, each with its own description.

## Ready-to-use rewrites

All facts below come from the site. Nothing is invented; open items are `[confirm]`.

### Opening (replaces the first two paragraphs)

> Slow or blocked drains in Riverside? Oakline Plumbing clears kitchen, bathroom and main sewer lines with drain snakes and hydro-jetting, and we camera-inspect lines that keep clogging so we can fix the cause, not just the clog. We serve Riverside and nearby towns `[confirm: list the towns]`. Call (555) 010-0100 `[confirm number]`.

### Who does the work (keep the repeated paragraph once, add the about-page facts)

> Oakline is family-owned and has served homes and small businesses since 2010. Owner Dana Reyes is a licensed master plumber `[confirm: add the CSLB license number]`. Our licensed plumbers arrive on time, explain the problem in plain words and clean up before we leave.

(From the about page: "Family-owned since 2010. Owner Dana Reyes is a licensed master plumber." "Over fifteen years" and "since 2010" agree for 2026, but "since 2010" won't need updating each year.)

### How we fix a drain (new section, H2 "How we clear your drain")

> 1. **Find the blockage.** `[confirm: what the plumber checks first]`
> 2. **Clear it.** For most sink, tub and toilet clogs we use a drain snake. For grease, roots or heavy buildup in larger lines we use hydro-jetting, a high-pressure water jet that scours the inside of the pipe `[confirm wording]`.
> 3. **Look inside if it keeps coming back.** We run a camera down lines that keep clogging, so you can see what's causing it, such as roots, a sagging pipe or a break `[confirm the typical causes you find]`.
> 4. **Tell you the options and the price before further work.** `[confirm this is how you work]`

### What it costs (new section, H2 "What drain cleaning costs")

> `[confirm one of these, whichever is true]` We charge a `$[ ]` service-call fee, which covers `[ ]` / We don't charge to come out; we quote before we start. Most drain clears cost `$[ ]–$[ ]`; hydro-jetting and camera inspections are priced `[ ]`. We give you the price before we start work `[confirm]`.

Never publish a number here that the owner hasn't confirmed.

### Questions customers ask (new section, visible on the page)

**How fast can you come?**
For emergencies such as an overflowing toilet, we answer the phone around the clock and can usually be with you within two hours. For non-urgent drain cleaning, `[confirm: same day / next day / typical wait]`. Call (555) 010-0100.
*(Source: the emergency page, "We answer the phone around the clock and can usually be with you within two hours." Confirm it applies to drain jobs too.)*

**Do you charge to come out?**
`[confirm: call-out fee amount and what it covers, or "no call-out fee, free quote"]`.

**Can you fix a drain that keeps clogging?**
Yes. When a drain keeps clogging, we camera-inspect the line to find out why, then clear it with a snake or hydro-jetting `[confirm: and repair the pipe if it's damaged]`.

**Do you do sewer lines?**
Yes, we clear main sewer lines as well as kitchen and bathroom drains, using hydro-jetting and camera inspection. `[confirm: do you also repair or replace sewer lines, e.g. trenchless?]`

### Questions for the owner

1. Do you charge a call-out or service fee? How much, and is it waived or credited if you do the job?
2. What's a typical price range for a basic drain clear, hydro-jetting and a camera inspection?
3. How soon can you usually come for a non-emergency drain job? Is the two-hour emergency promise true for drains too?
4. Do you repair or replace sewer lines, or only clear and inspect them? Trenchless?
5. Which towns near Riverside do you cover?
6. Your CSLB license number, to show on the page.
7. Which phone number is right for customers: (555) 010-0100 or (555) 010-0199? Is one a 24/7 line?
8. Is the business name "Oakline Plumbing" or "Oakline Plumbing & Drain Co."? The site uses both.
9. Any guarantee on drain work (for example, a re-clear if it clogs again within X days)?
10. Can you add two or three real photos of your crew, truck or camera inspection, and a short real review that mentions drains?

## Structured data

Now: this page has none. The homepage has a `Plumber` block named **"Oakline Plumbing & Drain Co."**, while the visible site everywhere says "Oakline Plumbing"; its `url` is just `/` and it has no country code on the phone. Fix the name on the homepage to match whatever the owner confirms, use the full URL, and add this `Service` block to the drain cleaning page (confirm the phone first):

```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "Drain cleaning",
  "serviceType": "Drain cleaning",
  "description": "Drain cleaning for kitchen, bathroom and main sewer lines in Riverside, CA, using drain snakes and hydro-jetting, with camera inspection for lines that keep clogging.",
  "areaServed": [
    { "@type": "City", "name": "Riverside" }
  ],
  "provider": {
    "@type": "Plumber",
    "name": "Oakline Plumbing",
    "url": "https://oaklineplumbing.example/",
    "telephone": "+1-555-010-0100",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "12 Mill Street",
      "addressLocality": "Riverside",
      "addressRegion": "CA",
      "postalCode": "90000",
      "addressCountry": "US"
    }
  },
  "url": "https://oaklineplumbing.example/services/drain-cleaning/"
}
```

Add the towns to `areaServed` only once they're listed visibly on the page. No `aggregateRating`, no FAQPage (Google stopped showing FAQ rich results on 2026-05-07; the questions block is for people). After publishing, check it with Google's Rich Results Test or the Schema Markup Validator.

Also check the ZIP code: the footer and markup say **Riverside, CA 90000**. Riverside ZIP codes are in the 925xx range, so 90000 may be a placeholder `[confirm]`.

## Links to add

- Homepage "Our services" list: already links here with "Drain cleaning". Good.
- This page → Emergency plumbing, anchor text "24/7 emergency plumbing" (in the "How fast can you come?" answer).
- This page → About, anchor text "meet owner Dana Reyes, licensed master plumber".
- This page → Contact, anchor text "call or email us for a quote" (until the booking page exists).
- Emergency plumbing page → this page, anchor text "drain cleaning in Riverside".

## Findings

**1. Can be found**
- F1 ★ **OK.** No `noindex`/`nosnippet` meta tag or `X-Robots-Tag` header; page returns HTTP 200.
- F2 ★ **Fix.** robots.txt `User-agent: OAI-SearchBot` / `Disallow: /services/`. Live: OAI-SearchBot, Claude-SearchBot, PerplexityBot get HTTP 403 (confirmed with curl) while browser, Googlebot and bingbot get 200; `Server: cloudflare`. ChatGPT-User, Claude-User, Perplexity-User got through. GPTBot (training) blocked in robots.txt, the owner's choice and not a finding.
- F3 **OK.** All content is in text; no images or PDFs.

**2. Title and description**
- T1 ★ **Fix.** "Drain cleaning | Oakline Plumbing": no town.
- T2 **Fix.** Meta description is identical to the title. Same pattern on every page.

**3. The opening**
- O1 ★ **Fix.** H1 "Drain cleaning". The first sentence says what, the second says where ("Serving Riverside and nearby towns"), but the business isn't named in the opening and the town isn't in the H1.

**4. Substance**
- S1 ★ **Fix.** Good specifics in one sentence (snakes, hydro-jetting, camera inspection, sewer lines), then nothing else: no process, timing, area list, guarantee or real situations. See Questions for the owner.
- S2 ★ **Fix.** One paragraph repeated 12 times on this page and on the homepage, about and emergency pages.
- S3 ★ **Fix.** `pricing: []` in the scan; no price, call-out fee or estimate wording anywhere on the site.
- S4 **Fix.** Of the four customer questions: "sewer lines" and "keeps clogging" are touched on in one sentence; "how fast" only on the emergency page; "charge to come out" nowhere.
- S5 **Not checked.** No web search was available in this run, so no competitor pages were compared.

**5. Proof and trust**
- P1 ★ **Fix.** "Licensed plumbers" and "over fifteen years" only, buried in the repeated paragraph. No license number, reviews, photos or guarantee on this page.
- P2 **Fix (easy).** The about page names "Owner Dana Reyes … licensed master plumber"; this page names no one.

**6. Next step**
- N1 ★ **Fix.** "Book online" → `/book-online/` returns HTTP 404. Phone isn't a `tel:` link. Footer phone (555) 010-0100 vs contact page (555) 010-0199.

**7. Structure and links**
- L1 **Fix.** Only an H1; no H2s. Suggested H2s: How we clear your drain · What drain cleaning costs · Questions customers ask · Who does the work.
- L2 **OK, could be better.** Linked from the homepage and nav; no in-text links to related pages.
- L3 **Suggest.** No images. Real photos of a camera inspection or the crew would help.

**8. Structured data**
- D1 ★ **Fix.** No markup on this page; homepage `Plumber` name "Oakline Plumbing & Drain Co." differs from the visible name "Oakline Plumbing"; relative `url`; no `addressCountry`.

**9. Freshness**
- R1 **OK, with a note.** "Over fifteen years" matches "since 2010" in 2026. Saying "since 2010" avoids it going stale.

## What this review can't see

- Competitor pages for "drain cleaning in Riverside" (S5): not checked, because no web search was available.
- Whether the Cloudflare block reaches the real vendors' IP addresses: the test ran from this computer. Confirm in Cloudflare's security events.
- How the page performs: Search Console's Performance report, filtered to this page, shows the searches that lead to it.
- Whether AI tools cite the page. No tool can see that reliably; Google warns against tools that promise ranking success.
