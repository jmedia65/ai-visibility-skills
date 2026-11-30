# Reading the crawler access results and wording the fixes

How to turn `scripts/check_ai_access.py` output into findings and fixes. Background on each bot and the limits of the test: `crawlers.md`.

## How to read it

- Blocked **training** bots with allowed **search** bots is a deliberate, valid setup. Report it neutrally ("training bots are blocked; search bots are allowed, so AI tools can still cite you"). Do not recommend unblocking training unless the owner says they want it.
- Blocked **search or user-triggered** bots is a high-impact finding. Quote the rule.
- **Read the `Pattern` line first.** It sums up the live test and decides how you report it:
  - `ai_specific_block_likely`: **field insight:** robots.txt says "allow" while the CDN or firewall answers AI bots with 403 or a challenge page, and Googlebot and bingbot get through. The script flags each such bot as `KEY FINDING`. It is often the most valuable finding, because the owner believes they are open. Report it as "likely blocked" (confirmed with a second request tool) and include the confirm steps from `crawlers.md`.
  - `fake_bot_filter_likely`: Googlebot and bingbot were blocked too. The firewall is probably rejecting anything that claims to be a well-known bot from the wrong address. Normal protection, not evidence against AI bots. One line in the findings, plus the confirm steps as an optional check. Not a top fix on its own.
  - `client_flagged_only`: the firewall reacted to the test tool (Python), and `curl` got the real page. **Not a finding.** At most one line saying the live test passed on the second try.
  - `none`: all good.
- `different` means the bot got a much smaller page. It can be a bot-check page the script did not recognise, or a stripped page. Mention it as "worth checking", not as a block.
- If the output says `curl` was not found, every block is unconfirmed: say so and lower your confidence.
- A site-wide `noindex` or `nosnippet` on the homepage is critical: it hides the page from search and AI features.
- `baseline_failed`: the normal browser request itself failed, so nothing can be compared with it. Each bot still has its own result: bots that got the real page count as allowed, while a block or challenge is "not comparable" and is never reported as an AI block. robots.txt results still count, so a robots.txt block on a bot is still reported. Say the site may reject automated requests, be down or have a server error, and suggest re-running later, or a second opinion from the AI Bot Analyzer, which tests from a server.
- A robots.txt that is unreachable or returns a server error (5xx) may be read by crawlers as "block everything" (see `crawlers.md`). Report it as high impact even when the pages load.
- `llms.txt` is informational only. Never present a missing `llms.txt` as a problem or a fix.

## Fix templates

- **AI-specific firewall block:** "In [CDN name, if known], find the setting that blocks AI bots and allow at least `OAI-SearchBot`, `ChatGPT-User`, `Claude-SearchBot`, `Claude-User`, `PerplexityBot` and `Perplexity-User`. You can keep blocking training bots (`GPTBot`, `ClaudeBot`) if you prefer." Add the Cloudflare steps below when the site is on Cloudflare. Effort: minutes, if the owner or web person has access.
- **robots.txt block:** give the exact lines to delete or change, and the replacement. Remember that a bot with its own `User-agent` group ignores the `*` group, so copy any `*` rules the owner wants to keep (for example `Disallow: /wp-admin/`) into that bot's group.
- **Page-level block:** name the page and the exact tag or header (`<meta name="robots" content="noindex">`, `X-Robots-Tag: nosnippet`), and say where it usually comes from (an SEO plugin setting, a "discourage search engines" checkbox, a staging setting left on).

## Cloudflare steps

Checked against Cloudflare's own documentation on **2026-11-30**. Menu names change, so if a step doesn't match, search Cloudflare's docs for "AI Crawler and Agent access policies" or "AI Crawl Control".

1. **AI Crawler and Agent access policies** (previously "Configure AI bot policies"): in the Cloudflare dashboard, go to **Security** > **Settings**, filter by **Bot traffic**, and open **AI Crawler and Agent access policies**. There are three policies: **Search**, **Agent** and **Training**. Set **Search** and **Agent** to **Allow (do not block)** so AI tools can find and cite the site. Set **Training** to the owner's choice (**Block**, **Disallow** or **Allow**). New domains start with all three on Allow, so a block here was switched on by someone.
2. **AI Crawl Control** (formerly AI Audit, available on all plans): open **AI Crawl Control**, then the **Security** tab. The **Crawlers** table lists each AI crawler with its requests and action. In the **Action** column, set the search and user-triggered crawlers (`OAI-SearchBot`, `ChatGPT-User`, `Claude-SearchBot`, `Claude-User`, `PerplexityBot`, `Perplexity-User`) to **Allow**.
3. **Bot Fight Mode:** this free setting challenges bot traffic across the whole site and can't be customized with exceptions. If the security log shows it challenging AI search bots, the owner has to choose between keeping it on and letting those bots in. The paid Super Bot Fight Mode allows exceptions.
4. **Managed robots.txt:** with **Enable Bot Preference Sync** on, Cloudflare adds its own lines to the top of robots.txt. If the live robots.txt has rules the owner didn't write, this is the likely source. Change them through the policies in step 1, not by editing the file.
5. **Confirm:** go to **Security** > **Analytics**, open the **Events** tab and look for the bot names above. The **Service** field shows which setting acted (for example **Bot Fight Mode**).

## Other firewalls, hosts and plugins

Sucuri, Wordfence, Imperva, other CDNs and many web hosts have their own bot settings. Tell the owner to look in the bot, firewall or security settings for anything that blocks "AI bots", "AI crawlers", "scrapers" or "bad bots", then check the security events or firewall log for the bot names. If the setting is hard to find, search the provider's help pages for "block AI bots". Never guess menu names for a provider whose docs you haven't checked.
