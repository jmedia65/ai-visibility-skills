# Changelog

## 2.2.1 (2026-11-30)

- **Fix: two skills could fail to load in strict tools.** The descriptions of `ai-bot-access-check` and `gbp-audit` contained a colon that strict YAML readers (GitHub's preview, and possibly Codex and other installers) reject. All skill descriptions are now quoted, and a test blocks unquoted colons from coming back.
- **README:** says exactly which profile link `gbp-audit` needs (the **Share** link, starting with `share.google/`) and how to get it.

## 2.2.0 (2026-11-30)

- **New skill: `gbp-audit`.** Audits a Google Business Profile against Google's own published rules and the top local competitors. Works from the profile link, a few screenshots or pasted details: no paid tools, API keys or logins. Gives "X of Y essentials in place", the top 5 fixes (suspension risks such as keywords in the business name first), a competitor table, and ready-to-paste drafts: description (750 characters at most), categories, services, post ideas, a review request and reply templates. Every rule links to Google's help pages (checked 2026-11-30).
- The site scan is now shared with `gbp-audit`, which compares the profile's name, phone, hours and links with the website.
- The audit's description sends deep profile questions to `gbp-audit`. Trigger evals check all three skills stay in their lanes (45 cases).
- The fixture site gains a pasted Google Business Profile with 12 planted problems (`evals/fixtures/oakline-plumbing/gbp-pasted.md`).

## 2.1.1 (2026-11-30)

- **Codex shows proper skill names:** "AI Visibility Audit" and "AI Bot Access Check" instead of "Ai Visibility Audit". Each skill now has an `agents/openai.yaml` with its display name, a short description and a starter prompt. Claude Code ignores this file.

## 2.1.0 (2026-11-30)

- **New skill: `ai-bot-access-check`.** A quick check of whether AI crawlers and AI search bots can reach a site: robots.txt, live tests that catch firewall and CDN blocks, and page-level `noindex`/`nosnippet`. It compares the setup with what the owner wants (for example block training, allow search) and writes the fix: the lines to change, a complete proposed robots.txt built from the current one, and firewall steps, including Cloudflare's current settings.
- **Shared reading guide.** How to read the crawler test and word the fixes now lives in `shared/references/access-results.md`, used by both the audit and the new skill. It adds Cloudflare's current setting names (checked 2026-11-30).
- **Profiles remember AI crawler preferences:** whether the owner allows AI training bots, and which CDN or firewall the site runs behind.
- **Codex shows the pack as "AI Visibility Skills"** with an icon and description.
- The audit's description now sends crawler-only questions to `ai-bot-access-check`. Trigger evals check both skills stay in their lanes.

## 2.0.0 (2026-11-30)

The repository becomes **AI Visibility Skills**, a pack of skills. It was `ai-visibility-audit`. The old GitHub address redirects here.

- **New install names.** The Claude Code and Codex plugin is now `ai-visibility-skills`. If you installed version 1, uninstall `ai-visibility-audit@ai-visibility-audit` and install the pack (see the README). The skill itself keeps the name `ai-visibility-audit`.
- **Skills live in `skills/`.** Install one with `npx skills add jmedia65/ai-visibility-skills --skill ai-visibility-audit`, or install them all.
- **Codex plugin marketplace.** `codex plugin marketplace add jmedia65/ai-visibility-skills`.
- **Business folders.** The audit keeps each business's facts in `<business>/profile.md` and each run in `<business>/runs/<date>-ai-visibility-audit/`, so re-audits and the next skills don't ask the same questions again. Reports from version 1 in the working folder are still picked up for re-audit comparisons.
- **For contributors.** Shared scripts and references live in `shared/` and are copied into each skill by `tools/sync_shared.py`. Tests check that the copies are current and the manifests agree. Trigger evals for `claude plugin eval` live in `evals/`, with a fictional test site in `evals/fixtures/`.

## 1.0.0 (2026-11-27)

First release of the `ai-visibility-audit` skill.
