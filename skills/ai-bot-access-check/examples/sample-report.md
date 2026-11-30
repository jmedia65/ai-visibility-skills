# AI bot access check: oaklineplumbing.example

Sample report for a fictional business. 2026-11-30 · Pages tested: https://oaklineplumbing.example/, https://oaklineplumbing.example/services/drain-cleaning/ · Bot list checked against vendor docs on 2026-11-27

## Verdict

ChatGPT search, Claude search and Perplexity search are **likely blocked by your firewall (Cloudflare)**. They got HTTP 403 while a normal browser, Googlebot and Bing got the real page. On top of that, your robots.txt keeps ChatGPT search out of your `/services/` pages. Training is only partly blocked: GPTBot is kept out, but ClaudeBot, Google-Extended and Applebot-Extended are still allowed to collect pages for training.

**What you want, as we understood it:** block AI training, stay in AI search (you told us).

## Results by bot

robots.txt is a file that tells crawlers which pages they may visit. "Live test" means we requested the page while identifying as that bot.

| Job | Bot (company) | robots.txt | Live test | Verdict |
|---|---|---|---|---|
| Search | OAI-SearchBot (OpenAI, ChatGPT search) | homepage allowed; `Disallow: /services/` in its own group | HTTP 403 on both pages, confirmed with curl | **Likely blocked by firewall** + **blocked by robots.txt on /services/** |
| Search | Claude-SearchBot (Anthropic) | allowed (`*` group: `Allow: /`) | HTTP 403 on both pages, confirmed with curl | **Likely blocked by firewall** |
| Search | PerplexityBot (Perplexity) | allowed (`*` group) | HTTP 403 on both pages, confirmed with curl | **Likely blocked by firewall** |
| Search | Googlebot (Google, incl. AI Overviews/AI Mode) | allowed | HTTP 200 on both | Open |
| Search | bingbot (Microsoft) | allowed | HTTP 200 on both | Open |
| Search | Applebot (Apple) | allowed | HTTP 200 on both | Open |
| User-triggered | ChatGPT-User (OpenAI) | allowed | HTTP 200 on both | Open |
| User-triggered | Claude-User (Anthropic) | allowed | HTTP 200 on both | Open |
| User-triggered | Perplexity-User (Perplexity) | allowed | HTTP 200 on both | Open |
| Training | GPTBot (OpenAI) | `Disallow: /` in its own group | HTTP 200 (robots.txt is what counts) | Blocked by robots.txt: your choice |
| Training | ClaudeBot (Anthropic) | allowed (`*` group) | HTTP 200 on both | **Open: doesn't match your wish to block training** |
| Rule only | Google-Extended (Google) | allowed (`*` group) | never visits pages | **Allowed: doesn't match your wish** |
| Rule only | Applebot-Extended (Apple) | allowed (`*` group) | never visits pages | **Allowed: doesn't match your wish** |

**Firewall pattern:** AI search bots were turned away while Googlebot and bingbot got through. That points to a setting that blocks AI bots specifically, most likely in Cloudflare (the site's responses show Cloudflare). Oddly, the AI *training* bots got through while the *search* bots were blocked: the opposite of what you want.

**Page-level settings:** No `noindex` or `nosnippet` tags or `X-Robots-Tag` headers on the pages tested.

**robots.txt:** loads normally (HTTP 200). No `Sitemap:` line. llms.txt is not present; that's informational only, not a problem.

## What to change

### 1. Let AI search bots through Cloudflare

**Why:** OAI-SearchBot, Claude-SearchBot and PerplexityBot build the indexes ChatGPT, Claude and Perplexity search from. While they get 403, the site is unlikely to show up in those answers.
**Who:** whoever has Cloudflare access · **Effort:** minutes

1. Cloudflare dashboard > **Security** > **Settings**, filter by **Bot traffic**, open **AI Crawler and Agent access policies**. Set **Search** and **Agent** to **Allow (do not block)**. Set **Training** to **Block** (matches your wish).
2. **AI Crawl Control** > **Security** tab > **Crawlers** table: set `OAI-SearchBot`, `ChatGPT-User`, `Claude-SearchBot`, `Claude-User`, `PerplexityBot`, `Perplexity-User` to **Allow**. You can set `GPTBot` and `ClaudeBot` to **Block**.
3. Check for a custom WAF rule matching these user agents, and whether **Bot Fight Mode** is on (it can't take exceptions; Super Bot Fight Mode can).
4. **Confirm:** **Security** > **Analytics** > **Events** tab, search for the bot names. The **Service** field shows which setting blocked them.

Menu names change; if a step doesn't match, search Cloudflare's docs for "AI Crawl Control".

### 2. Remove the robots.txt rule that keeps ChatGPT search off your service pages

**Why:** even after the firewall fix, OAI-SearchBot would still skip `/services/`, your most useful pages for "plumber near me" questions.
**Who:** web person · **Effort:** minutes

Delete these lines:

    User-agent: OAI-SearchBot
    Disallow: /services/

### 3. Block the remaining training bots in robots.txt

**Why:** you want to stay out of AI training, but only GPTBot is blocked. ClaudeBot (Anthropic), Google-Extended (Google Gemini training) and Applebot-Extended (Apple) are allowed. Blocking these does **not** remove you from Claude search, Google Search, AI Overviews or Apple search: those use different bots.
**Who:** web person · **Effort:** minutes

Add them to the GPTBot group (see the file below).

### Proposed robots.txt

    # Oakline Plumbing

    # Owner's choice: no AI training.
    User-agent: GPTBot
    User-agent: ClaudeBot
    User-agent: Google-Extended
    User-agent: Applebot-Extended
    Disallow: /

    # Everyone else, including AI search and user-triggered bots
    User-agent: *
    Allow: /

If you have a sitemap, add a `Sitemap: https://<your domain>/sitemap.xml` line at the end.

## What this check can't see

- The requests came from this computer, not from the AI companies' own servers, so firewalls may treat real bots differently. A confirmed block is strong evidence, not proof. The Cloudflare security log (fix 1, step 4) confirms it.
- It tested 2 pages. Other pages can have different rules.
- It doesn't show whether AI tools actually read or cite the site.
- Robots.txt is a request, not a lock: it stops well-behaved training bots, not all scrapers. The Cloudflare **Training: Block** setting enforces it.

## Check again

After the changes, ask: "Re-check AI bot access for https://oaklineplumbing.example/ and compare with AI-BOT-ACCESS-oaklineplumbing.example-2026-11-30.md". For a second opinion from a server instead of this computer, try the free [AI Bot Analyzer](https://ai-bot-analyzer.maxtermedia.com/?ref=ai-visibility-skills). It tests the same 13 bots as this check, sorted by job.
