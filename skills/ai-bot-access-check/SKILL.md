---
name: ai-bot-access-check
description: "Check whether AI crawlers and AI search bots (OpenAI/ChatGPT, Anthropic/Claude, Perplexity, Google, Bing, Apple) can actually reach a website, and fix what blocks them. Reads robots.txt, tests each bot live to catch firewalls and CDNs such as Cloudflare that silently block AI bots, and checks pages for noindex and nosnippet. Gives a verdict per bot (training, search, user-triggered), compares the setup with what the owner wants (for example block AI training but stay in AI search), and writes the exact robots.txt lines and firewall steps to fix it. Use when someone asks whether GPTBot, ClaudeBot, PerplexityBot, OAI-SearchBot or other AI bots can crawl a site, whether robots.txt or Cloudflare is blocking AI, how to block AI training without disappearing from AI search, or wants a quick AI crawler check. Not for a full AI visibility audit of content, reviews, Business Profile and AI answers: use ai-visibility-audit for that."
license: MIT
compatibility: "Needs network access. The bundled script needs Python 3.9+ (standard library only, no installs). curl, if present, double-checks every block."
metadata:
  author: Max Braglia
  homepage: https://maxbraglia.com
  repository: https://github.com/jmedia65/ai-visibility-skills
---

# AI bot access check

Tells the owner, bot by bot, whether AI tools can reach their site, and hands them the exact change that fixes any block they didn't intend. It is the quick, focused version of area 1 of `ai-visibility-audit`.

**The fix is the product.** The owner should come away knowing which AI tools can and can't read the site, whether that matches what they want, and what to paste or switch to change it.

## Ground rules

- **Evidence or "not checked".** Every verdict cites the robots.txt rule, the status code or the script output line behind it. If something couldn't be tested, say "not checked" and why. Never guess.
- **Respect the owner's choices.** Blocking AI *training* bots while allowing *search* bots is a valid setup, not a mistake. Never recommend unblocking training unless the owner says they want it.
- **Strong evidence, not proof.** The test runs from this computer, not from the AI companies' servers. Say "likely blocked" for a confirmed block, and give the owner a way to confirm it.
- **Plain English.** Explain a technical term in one line the first time (e.g., "robots.txt (a file that tells crawlers which pages they may visit)"). No hype, no promises that unblocking brings citations or traffic.
- **Stay in bounds.** Only request the site's own pages and robots.txt. No logins, no changes to the site, no paid services. Don't write to the site's files or settings unless the user asks you to and you're working in the site's own code.

## Workflow

The script lives in `scripts/` next to this file. Use this skill's own directory to build its path.

### Step 0: Set up the business folder

Read `references/business-folder.md`, then:

1. Find this business's folder in the working folder (a folder whose `profile.md` lists the same website), or create one named after the domain (e.g. `oaklineplumbing-com`) if there's none. A quick check doesn't need the business name.
2. If `profile.md` exists, read it. Its **AI crawler preferences** say what the owner wants; respect them.
3. Create this run's folder, `<business folder>/runs/<YYYY-MM-DD>-ai-bot-access-check/`. Below it is called `<run>`.

```bash
mkdir -p <business folder>/runs/<YYYY-MM-DD>-ai-bot-access-check
```

All output goes in `<run>`, never loose in the working folder, unless the user or task names a different place.

### Step 1: Run the check

The user must give a website URL (or the profile must have one). If not, ask for it and stop. Don't ask anything else first: run the check straight away.

```bash
python3 <skill-dir>/scripts/check_ai_access.py <url> --json <run>/access.json
```

It reads robots.txt for 13 AI and search crawlers, then requests the homepage and one inner page as a normal browser and as each crawler, re-tests every block with `curl`, and ends with a **Pattern** line that sums up the live test.

- To test a page the user cares about (a service page, a booking page), add `--inner <url>`. For more than one extra page, run the script once per page, saving each as `<run>/access-<page>.json`. Three pages at most.
- If `python3` isn't available, read robots.txt and the pages with your own fetch tools, and mark the live bot test "not checked: needs Python to send requests as each crawler".

### Step 2: Read the results

Read `references/crawlers.md` (what each bot does, the limits of the test) and `references/access-results.md` (how to read each result and the `Pattern` line). Then sort every bot into one of three jobs: **training**, **search** or **user-triggered**. Google, Bing and Apple's main crawlers count as search.

For each bot, the verdict is:

- **Open:** robots.txt allows it and the live test got the real page.
- **Blocked by robots.txt:** quote the rule and the group it came from.
- **Likely blocked by the firewall or CDN:** robots.txt allows it, but the live test got a block or challenge page, confirmed with `curl` (`KEY FINDING` in the output).
- **Rule only:** `Google-Extended` and `Applebot-Extended` never visit pages; only their robots.txt rule matters.
- **Not checked:** say why.

Also report page-level blocks (`noindex`, `nosnippet`, `none`, `max-snippet:0`) on the tested pages, and whether robots.txt itself loads.

### Step 3: Compare with what the owner wants

Use the owner's intent, in this order: what the user said in this conversation, the profile's **AI crawler preferences**, then what the current robots.txt implies (training bots blocked on purpose usually means "block training, allow search"). If none of these tells you, assume the owner wants AI search and user-triggered bots allowed, and leaves training as it is.

A blocked **search** or **user-triggered** bot almost never matches what an owner wants: it removes the site from that AI tool's answers. Flag it as the main finding. A blocked training bot is a finding only if the owner said they want to allow training.

Save the intent you used to the profile's **AI crawler preferences**, marked `(guess)` unless the user confirmed it, and note the CDN or firewall name if the output showed one.

### Step 4: Write the fixes

Read `references/robots-recipes.md`. For each mismatch, give the exact change:

- **robots.txt:** quote the lines to delete or change, then give the **complete proposed robots.txt** in one code block, built from the owner's current file: keep their sitemap lines and their rules for other bots and folders, and change only what's needed. Never hand over a generic file that drops their existing rules.
- **Firewall or CDN:** use the Cloudflare steps in `references/access-results.md` when the output shows Cloudflare, or the general steps for other providers. Always add how to confirm it in the provider's security log.
- **Page-level tags:** name the page, the exact tag or header, and where it usually comes from.

Order the fixes: blocked search or user-triggered bots first, then page-level blocks, then anything else. If nothing needs fixing, say so plainly. That's a good result, not a failure.

### Step 5: Write the report

Read `references/report-template.md` and follow it. Save the report as `<run>/AI-BOT-ACCESS-<domain>-<YYYY-MM-DD>.md` (domain without `www.`). If an earlier run of this skill exists for the same domain, add the "Change since last check" section. Then give a short summary in chat: the verdict in one or two sentences, the fixes in priority order, and the report's path.

Before saving, check that every verdict has evidence, every block is labeled "likely" with its confirm step, the proposed robots.txt keeps the owner's own rules, and the report and `access.json` are in `<run>`.

If other skills from the AI Visibility Skills pack are available to you, end the chat summary with one line suggesting the full audit (`ai-visibility-audit`) for the rest of the picture: content, reviews, Business Profile and AI answers. Suggest only; never run another skill yourself.

An example of a finished report, for a fictional business, is in `examples/sample-report.md`.

## What this skill doesn't do

It doesn't change the site or its firewall, verify real bot traffic in server logs (it tells the owner how), check whether AI tools actually cite the site, or audit content, reviews or the Business Profile. It says so in the report's "What this check can't see" section.
