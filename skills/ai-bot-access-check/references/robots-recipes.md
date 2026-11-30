# robots.txt recipes

Building blocks for the proposed robots.txt. Bot names and jobs come from `crawlers.md`; re-check that file's date before relying on them. Always start from the owner's current robots.txt and change only what's needed.

## Rules that trip people up

- **A bot with its own group ignores the `*` group.** If the file has `User-agent: *` with `Disallow: /wp-admin/`, and you add a `User-agent: OAI-SearchBot` group, OAI-SearchBot no longer follows the `/wp-admin/` rule. Copy the `*` rules the owner wants to keep into each new group.
- **The most specific path wins.** Within a group, the longest matching rule decides. `Allow: /services/` beats `Disallow: /`.
- **Several names can share a group:** list them one per `User-agent:` line, then the rules.
- **Keep `Sitemap:` lines.** They sit outside groups and apply to every crawler.
- **A missing file (404) means "everything allowed".** A file that errors (5xx) or can't be reached may mean "everything blocked" (RFC 9309).
- **Google AI Overviews and AI Mode follow `Googlebot`**, not `Google-Extended`. To limit them, use page-level controls (`nosnippet`, `max-snippet`, `data-nosnippet`), never a Googlebot block, which would remove the site from Google Search.
- **User-triggered bots may not follow robots.txt.** OpenAI says its rules "may not apply" to `ChatGPT-User`, and Perplexity says `Perplexity-User` generally ignores them. Blocking those reliably needs a firewall rule.

## Recipe A: allow AI search, block AI training

The most common choice. Search and user-triggered bots stay allowed through the `*` group.

```
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
User-agent: Applebot-Extended
Disallow: /

User-agent: *
Allow: /
```

## Recipe B: allow everything

Delete every `User-agent` group that blocks an AI bot. If nothing else is left, this is enough:

```
User-agent: *
Allow: /
```

## Recipe C: block all AI tools

Only when the owner says they want to stay out of AI answers entirely. Tell them the cost first: the site disappears from ChatGPT search, Claude and Perplexity answers. Google AI Overviews still follow `Googlebot` (see above).

```
User-agent: GPTBot
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: ClaudeBot
User-agent: Claude-SearchBot
User-agent: Claude-User
User-agent: PerplexityBot
User-agent: Perplexity-User
User-agent: Google-Extended
User-agent: Applebot-Extended
Disallow: /

User-agent: *
Allow: /
```

## Fixing a partial block

When robots.txt blocks a search bot from part of the site (for example `User-agent: OAI-SearchBot` with `Disallow: /services/`), the fix is usually to delete that group, so the bot falls back to the `*` group. Quote the exact lines to delete. If the owner meant to keep that bot out of one private folder, keep the group and narrow it to that folder only.
