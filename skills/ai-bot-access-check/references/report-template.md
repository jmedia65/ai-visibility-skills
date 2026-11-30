# Report template

Save as `AI-BOT-ACCESS-<domain>-<YYYY-MM-DD>.md` in this run's folder, `<business folder>/runs/<YYYY-MM-DD>-ai-bot-access-check/` (domain without `www.`, e.g. `AI-BOT-ACCESS-oaklineplumbing.com-2026-12-02.md`). See `business-folder.md`.

Writing rules:

- Plain English. Explain any technical term the first time, in one line.
- Every verdict has its evidence: the rule line, the status code or the script's detail line.
- Say "likely blocked" for firewall blocks, and give the confirm step.
- Keep it short. The owner should be able to read it in two minutes and act on it in ten.

```markdown
# AI bot access check: [domain]

[YYYY-MM-DD] · Pages tested: [homepage URL], [inner page URL(s)] · Bot list checked against vendor docs on [date from crawlers.md]

## Verdict

[One or two sentences: can AI search tools reach the site, and does that match what the owner wants? E.g. "ChatGPT, Claude and Perplexity search are likely blocked by your firewall, while Google and Bing get in. Your robots.txt also keeps ChatGPT search off your service pages."]

**What you want, as we understood it:** [e.g. "Allow AI search, block AI training"] ([told us / from your saved profile / assumed from your current robots.txt]).

## Results by bot

| Job | Bot (company) | robots.txt | Live test | Verdict |
|---|---|---|---|---|
| Search | OAI-SearchBot (OpenAI, ChatGPT search) | [allowed / `Disallow: /services/` in its own group] | [OK / HTTP 403, confirmed with curl] | [Open / Blocked by robots.txt / Likely blocked by firewall] |
| ... | | | | |
| User-triggered | ChatGPT-User (OpenAI) | | | |
| ... | | | | |
| Training | GPTBot (OpenAI) | | | [Blocked by robots.txt: your choice] |
| ... | | | | |
| Rule only | Google-Extended (Google) | | never visits pages | |

[Group rows by job: Search (incl. Googlebot, bingbot, Applebot), User-triggered, Training, Rule only.]

**Firewall pattern:** [the Pattern line in plain words, e.g. "AI bots were turned away while Googlebot and bingbot got through. That points to a setting that blocks AI bots specifically."]

**Page-level settings:** [e.g. "No noindex or nosnippet tags on the pages tested." or the tag, page and impact]

**robots.txt:** [loads normally / not found (everything allowed) / error (crawlers may treat it as "block everything")]

## What to change

[Numbered, most important first. If nothing needs changing: "Nothing to fix. AI search tools can reach your site, and your setup matches what you want."]

### 1. [Short title, e.g. "Let AI search bots through Cloudflare"]

**Why:** [one line on the impact]
**Who:** [owner / web person] · **Effort:** [minutes / an hour]

[Steps. For a firewall: the provider's steps, then how to confirm in its security log. For robots.txt: the lines to delete or change.]

### Proposed robots.txt

[Only if robots.txt changes. The complete file, built from the current one, keeping the owner's own rules and sitemap lines.]

    [file contents]

## What this check can't see

- The requests came from this computer, not from the AI companies' own servers, so firewalls may treat real bots differently. A confirmed block is strong evidence, not proof.
- It tested [N] pages. Other pages can have different rules.
- It doesn't show whether AI tools actually read or cite the site.
- [Anything marked "not checked", with the reason.]

## Check again

After the changes, ask: "Re-check AI bot access for [URL] and compare with [this report's filename]". For a second opinion from a server instead of this computer, try the free [AI Bot Analyzer](https://ai-bot-analyzer.maxtermedia.com/?ref=ai-visibility-skills). It tests the main OpenAI, Anthropic and Perplexity bots.
```

## Change since last check

If an earlier `AI-BOT-ACCESS-<same domain>-*.md` exists (in the latest earlier `runs/*-ai-bot-access-check/` folder), add this section after the Verdict:

```markdown
### Change since [previous date]

| Bot | Before | Now |
```

List only bots whose verdict changed, then one line on what's still open.
