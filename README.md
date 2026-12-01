<img src=".claude-plugin/icon.png" alt="" width="96" align="right">

# AI Visibility Skills

Free, open-source Agent Skills that check and fix how local and regulated service businesses show up in AI search: ChatGPT, Claude, Perplexity, Gemini, Google AI Overviews and AI Mode. Every finding comes with evidence, and every report ends with fixes you can do this week.

Built for the marketers, agencies, freelancers and consultants who look after dentists, law firms, accountants, advisory firms, clinics, contractors, home services and similar businesses, and for owners who do it themselves. Works with Claude Code, Codex, Cursor and other tools that support [Agent Skills](https://agentskills.io).

**No paid tools, no API keys, no logins.** Every skill works from what you already have: the website, a profile link, a few screenshots or pasted text. Nothing to subscribe to, and nothing costs credits.

![The full AI visibility audit running on a fictional CPA firm: the prompt, about four minutes of work sped up, then a score of 45 out of 100 and the top 5 fixes](assets/demo-full-audit.gif)

*The full audit on a fictional accounting firm (about 4 minutes, sped up). The test site is in `evals/fixtures/harbor-street-tax/`.*

## The skills

| Skill | What it does | Usage |
|---|---|---|
| [`ai-visibility-audit`](skills/ai-visibility-audit/SKILL.md) | Full audit of a business's AI visibility, with the five next fixes ranked by impact and effort | [How to use](#ai-visibility-audit) |
| [`ai-bot-access-check`](skills/ai-bot-access-check/SKILL.md) | Can ChatGPT, Claude, Perplexity and Google reach the site? Finds robots.txt and firewall blocks and gives a ready-to-paste fix. The agent version of the free [AI Bot Analyzer](https://ai-bot-analyzer.maxtermedia.com/?ref=ai-visibility-skills) | [How to use](#ai-bot-access-check) |
| [`gbp-audit`](skills/gbp-audit/SKILL.md) | Google Business Profile audit against Google's own rules and the top local competitors, from a link or a few screenshots, with ready-to-paste drafts: description, categories, services, posts, review request and replies | [How to use](#google-business-profile-audit) |
| [`ai-page-optimizer`](skills/ai-page-optimizer/SKILL.md) | Improves one page so Google, AI search and customers pick it, following Google's own guidance: drop-in rewrites, answers to real customer questions and corrected structured data | [How to use](#ai-page-optimizer) |
| [`ai-content-plan`](skills/ai-content-plan/SKILL.md) | What to publish or improve next, from customers' real questions, Search Console and the pages you already have: a 90-day plan with a brief per piece | [How to use](#ai-content-plan) |

⭐ **Star the repo** if it's useful. To hear when a new skill ships, click **Watch → Custom → Releases**.

## Quick start

### Claude Code

You need [Claude Code](https://claude.com/product/claude-code), in the Claude desktop app or in a terminal.

**1. Install.** Open a terminal and run:

```bash
claude plugin install ai-visibility-skills --marketplace jmedia65/ai-visibility-skills
```

On Claude Code older than 2.1.275, use these two commands instead:

```bash
claude plugin marketplace add jmedia65/ai-visibility-skills
```

```bash
claude plugin install ai-visibility-skills@ai-visibility-skills
```

**2. Open Claude Code in a folder.** In the Claude desktop app, start a new session in the Code tab and choose a folder. Or, in a terminal, go to a folder and type `claude`. A dedicated folder such as `ai-visibility` works best: each business you check gets its own subfolder there.

**3. Ask in plain words** (replace the parts in [brackets] with your details):

```
Audit https://example.com for a [business type] in [location]
```

The skill scans the site, then asks a few quick questions. Have the Google Business Profile link ready: search the business name on Google, click **Share** on its business panel, and copy the link (it starts with `share.google/`).

**Tip:** the desktop app gives the most complete audit. Its built-in browser lets the skill read the Google profile and check real Google AI Overviews.

More things to ask:

```
Why doesn't ChatGPT recommend us? Our site is https://example.com, we're a [business type] in [location]
```

```
Re-audit https://example.com and compare with last month's report
```

### Codex

**In the app:** open **Plugins**, choose **Add plugin marketplace**, enter `jmedia65/ai-visibility-skills` as the source (leave the other fields as they are) and click **Add marketplace**. Then install **ai-visibility-skills** from the **Personal** tab and start a new chat.

**In a terminal** (Codex CLI):

```bash
codex plugin marketplace add jmedia65/ai-visibility-skills
```

Then start `codex`, type `/plugins`, and install **ai-visibility-skills**.

### Other agents (Cursor and more)

Needs Node.js 22.20 or later. Install every skill:

```bash
npx skills add jmedia65/ai-visibility-skills -g
```

Or just one:

```bash
npx skills add jmedia65/ai-visibility-skills --skill ai-visibility-audit -g
```

Or download this repository and copy the folders you want from `skills/` into your agent's skills folder.

### Update or remove

```bash
claude plugin update ai-visibility-skills@ai-visibility-skills
```

```bash
claude plugin uninstall ai-visibility-skills@ai-visibility-skills
```

In Codex, `codex plugin marketplace upgrade` fetches the latest version.

### One folder per business

The skills keep each business's facts and history together, so you can look after many businesses from one place:

```
ai-visibility/
  oakline-plumbing/
    profile.md                          name, website, town, services, profile link, competitors, voice
    content-plan.md                     the living content plan, with what's done
    runs/
      2026-12-02-ai-visibility-audit/   each run's report and the data behind it
      2026-12-09-gbp-audit/
  riverside-family-dental/
    ...
```

The first skill you run asks a few questions and saves the confirmed answers in `profile.md`. The next skill reads it first and only asks for what's missing. Re-audits find the earlier report on their own. The folders stay on your computer; don't commit client folders to a public repository.

## How to use each skill

Each skill works on its own, and they all share the business folder, so what one skill learns, the next one reuses. Here's what to ask each one and what you get back.

### AI Visibility Audit

#### What you get

A report saved in the business's `runs/` folder, plus a short summary in chat. Here's an excerpt from the [full sample report](skills/ai-visibility-audit/examples/sample-report.md) for a fictional plumber:

> **Score: 51 / 100** (scored on 7 of 7 areas). This is a trend line for comparing future audits, not a grade.
>
> **Top 5 fixes**
>
> | # | Fix | Impact | Effort | Who |
> |---|-----|--------|--------|-----|
> | 1 | Let AI search bots through the firewall | High | Minutes | Web person |
> | 2 | Fix the booking link and Saturday hours on your Google profile | High | Minutes | Owner |
> | 3 | Use one business name everywhere | High | Minutes | Owner + web person |
> | 4 | Ask every customer for a review | High | Minutes a week | Owner |
> | 5 | Give water heaters and emergency call-outs their own pages | High | Hours | Web person |
>
> **1. Let AI search bots through the firewall.** Your site runs behind Cloudflare. When we requested your pages as `OAI-SearchBot` (ChatGPT search), `Claude-SearchBot` and `PerplexityBot`, Cloudflare answered with a "Just a moment..." check page instead of your site...

Every report has: a 3-sentence summary, the top 5 fixes, a scorecard, findings by area with evidence (URLs, quotes, status codes), the AI answer test, what wasn't checked and why, and a re-audit suggestion.

#### What it checks

| Area | What it looks at |
|---|---|
| 1. AI crawler access | robots.txt rules for 13 AI and search crawlers, then live requests with each crawler's user agent, to catch firewalls that silently block AI bots |
| 2. Clarity | Does the top of the homepage say who, where, what and for whom? Consistent name, address and phone, named people, valid structured data |
| 3. Service coverage | Does each main service have its own page, with direct answers and the location? |
| 4. Trust and proof | Review count, recency and detail vs competitors; testimonials; whether the site explains how pricing works |
| 5. Local presence | Business Profile details vs the website, and name variations across the web |
| 6. Content quality | Whether articles are original or copied word for word on other sites, on-topic, fresh, and lead to a next step |
| 7. AI answer test | 5-8 prospect-style prompts: an automatic web search approximation, up to 3 real Google AI Overview spot checks (if a browser is available), and a scorecard for you to run the prompts in ChatGPT, Perplexity, Gemini and Google AI Mode |

Each area gets a 0-5 rating. The overall score out of 100 counts only the areas that could be checked, and is capped at 59 if AI tools didn't recommend the business for any prompt (a well-built site that never gets recommended isn't doing well at AI visibility). It's meant as a trend line between audits, not a grade. Details: [scoring.md](skills/ai-visibility-audit/references/scoring.md).

#### Honest limits

- **The automatic AI answer test is an approximation.** It shows which pages web search surfaces, the sources AI tools are likely to draw from, not what ChatGPT actually answers. The report labels it everywhere and gives you the prompts to run the real test yourself.
- **The crawler test runs from your computer,** not from the AI companies' own servers. Firewalls sometimes react to the test itself, so every block is re-tested with a second tool and read as a pattern across all bots before it's reported. A confirmed block is strong evidence, not proof, and the report tells you how to confirm it in your firewall settings.
- **No logins and no scraping of Google Maps.** With a browser, it opens the profile link you give it once and reads what's shown. Otherwise it asks you to paste the details, or marks that area "needs your input" and gives you a 5-minute self-check.
- **AI Overview spot checks are seen once.** Real AI answers vary by person, place and time, so they're labeled as single observations.
- **Nothing is guessed.** Anything the audit couldn't see is listed under "What wasn't checked".
- It is not a rank tracker, a technical SEO crawler or a content writer. It doesn't promise rankings, citations or traffic, and it isn't legal or professional advice.

#### Optional connections

None are required. If your agent has these connected, the audit uses them:

- **Web search:** enables the automatic AI answer approximation, review lookups and the copied-content check. Without it, those checks are marked "not checked".
- **A real browser** (a browser pane or extension your agent can use): lets the audit read the Business Profile link and look at a few real Google AI Overviews.
- **Google Search Console, GA4 or an SEO data tool:** supports findings with real data, such as how many searches are for the business's name. The skill asks before using anything that costs credits.

### AI Bot Access Check

The quick, focused check: can AI tools actually reach the site, and is that what the owner wants? Ask:

```
Can ChatGPT, Claude and Perplexity reach https://example.com?
```

```
We want to stay out of AI training but be found in AI search. Is https://example.com set up right?
```

It reads robots.txt for 13 AI and search crawlers, requests the site as each one to catch firewalls and CDNs (like Cloudflare) that silently turn AI bots away, and checks pages for `noindex` and `nosnippet`. You get:

- a verdict for every bot, grouped by job: **training** (content used to train AI models), **search** (how AI tools find and cite the site) and **user-triggered** (fetching a page when someone asks about it),
- whether that matches what the owner wants. Blocking training while allowing search is a valid choice, and the skill keeps it,
- the exact fix: the lines to change, a complete proposed robots.txt built from the current one, and step-by-step firewall settings (Cloudflare's are included), with how to confirm the change in the security log.

The same limit as the audit applies: requests come from your computer, not the AI companies' servers, so a confirmed block is strong evidence, not proof. Here's a [sample report](skills/ai-bot-access-check/examples/sample-report.md) for a fictional plumber.

### Google Business Profile Audit

The Google Business Profile is what people see when they search for a business on Google or Maps, and most small businesses leave easy wins on it. This skill checks it against Google's own published rules and against the businesses that show up above it.

**No paid tools, no API keys, no logins.** Send whatever is easiest:

- the profile's **Share** link, if your agent has a browser (the Claude desktop app does). Search the business name on Google, click **Share** on the business panel and copy the link: it starts with `share.google/`. A Google Maps link (`maps.app.goo.gl/...`) works too. Or
- a few screenshots anyone can take: the business panel on Google, its reviews sorted by Newest, and Google's results for "[main service] in [town]", or
- the details pasted as text.

If you manage the profile, two more screenshots unlock the rest: **Edit profile** (categories and description) and **Performance** (the searches people used to find you). Ask:

```
Audit the Google Business Profile for [business name] in [location]
```

```
Why don't we show up on Google Maps? Here are screenshots of our profile.
```

You get:

- **"X of Y essentials in place"**, a simple count to compare at the next audit,
- **the top 5 fixes**, starting with anything that can get the profile suspended (like keywords in the business name), then wrong hours, phone or website link, then the primary category, reviews and content,
- **you vs the top local competitors**: category, rating and review count,
- **drafts ready to paste:** a description within Google's 750-character limit, category picks with the evidence behind them, a services list from the website, post ideas, a review request for every customer, and reply templates.

Every rule it applies links to Google's own help pages ([google-rules.md](skills/gbp-audit/references/google-rules.md)), and anything it couldn't see is marked "needs the owner", never guessed. Google says Business Profiles can help a business show up in its AI responses, but not exactly how, so the skill follows Google's published rules instead of guessing. Here's a [sample report](skills/gbp-audit/examples/sample-report.md) for a fictional plumber.

### AI Page Optimizer

Pick one page, usually the main service page, and make it the clearest, most specific answer for the customers it's meant for.

**Google's advice, not AI tricks.** Google says there's no special way to write for its AI features: no chopping pages into chunks, no AI-only files, no special markup. What works is a helpful page built on what only this business knows. That's what this skill does, using the business's own facts. Ask:

```
Optimize https://example.com/[service]/ for AI search
```

```
Why isn't our [service] page showing up in ChatGPT or Google? https://example.com/[service]/
```

It reads the page, checks that search engines and AI search bots can reach it, and asks you one thing that matters most: **the questions customers actually ask** about the service. You get:

- **the top 5 changes** for that page, starting with anything that keeps it out of search or AI answers,
- **a new title and meta description**, side by side with the current ones,
- **drop-in rewrites** in the business's voice: a clear opening, missing sections such as how the work is done or how pricing works, and a visible block that answers customers' real questions,
- **a complete, corrected structured data block** (the hidden code that describes the business to machines), using current schema.org types,
- **questions for the owner** where a fact is missing. It never invents prices, credentials or reviews, marking anything unconfirmed `[confirm]`, and it never removes required disclaimers.

Run it inside the website's own code and it can make the edits for you, after showing you the changes. Here's a [sample report](skills/ai-page-optimizer/examples/sample-report.md) for a fictional plumber.

### AI Content Plan

What should the business publish or improve next? Not a generic topic list: a short, realistic plan built from its own evidence. Ask:

```
Plan what we should publish next for https://example.com
```

It asks for the questions customers ask most (the single most useful input), what you publish (blog, newsletter, social) and how much you can manage, and, recommended, your **Search Console** data:

1. In Search Console, open **Performance** and pick a date range (3 months is a good start).
2. Click **Export** → **Download CSV**.
3. Send the downloaded zip as it is, or just these files from inside it: **`Queries.csv`**, **`Pages.csv`** and **`Filters.csv`**. The other files (Chart, Countries, Devices, Search appearance) aren't needed.

If Search Console also shows the **Generative AI performance report**, export that too: it shows which pages already appear in Google's AI Overviews and AI Mode. No Search Console? It still works from the site and your customers' questions.

You get:

- **what the evidence says:** what's working, searches you're almost winning, what people ask, and gaps such as a main service with no page,
- **a 90-day plan sized to your team**, with updates to pages that already rank before anything new,
- **a brief for each piece:** the angle only this business can take, an outline, the facts the owner must supply (never invented), links, and a newsletter and two social posts to reuse it,
- **a "not recommended" list**, such as near-identical pages for every nearby town, which Google treats as doorway pages,
- **`content-plan.md`** in the business folder, a living plan the next run picks up.

Here's a [sample report](skills/ai-content-plan/examples/sample-report.md) for a fictional plumber.

## Requirements

Network access, and Python 3.9 or later for the bundled scripts (standard library only, nothing to install). `curl`, which comes with macOS, Windows 10+ and most Linux, is used to double-check crawler blocks when present. Without Python, the audit still runs but skips the live crawler test.

## For contributors

Each skill is a self-contained folder in `skills/`. Scripts and references used by more than one skill live in `shared/`: edit them there, then copy them into the skills:

```bash
python3 tools/sync_shared.py
```

Run the tests (they also fail if a shared copy is out of date or the manifests disagree):

```bash
python3 -m unittest discover tests
```

Trigger evals for [`claude plugin eval`](https://code.claude.com/docs/en/plugin-evals) live in `evals/`. They make real model calls, so they cost a little each run:

```bash
claude plugin eval . --runs 1
```

The crawler list in [shared/references/crawlers.md](shared/references/crawlers.md) and `shared/scripts/check_ai_access.py` was checked against each vendor's documentation on the date shown there. Please include a link to the vendor's official page when proposing changes. See [CHANGELOG.md](CHANGELOG.md) for what changed in each version.

## Built by Max

I'm [Max Braglia](https://maxbraglia.com/?ref=ai-visibility-skills). I've spent 20+ years in content, SEO and websites, and I build practical AI tools for marketing.

- **[The Operator's Notebook](https://maxbraglia.substack.com/?ref=ai-visibility-skills):** my newsletter on putting AI to work in marketing. New skills are announced there first.
- **[MaxterMedia](https://maxtermedia.com/?ref=ai-visibility-skills):** AI implementation, tools and team training for small businesses and marketing teams.
- **[RIA Marketing Engine](https://riamarketingengine.com/?ref=ai-visibility-skills):** a separate business of mine, offering done-for-you marketing for independent investment advisory firms.

MIT License.
