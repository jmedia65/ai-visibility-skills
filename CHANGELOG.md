# Changelog

## 2.4.4 (2026-12-01)

- **New test site: a fictional CPA firm.** `evals/fixtures/harbor-street-tax/` is a small accounting firm website with 13 planted problems (a slogan instead of who, what and where, a deprecated schema type, two phone numbers, an accidental `noindex`, near-identical town pages, a search bot blocked in robots.txt and another blocked by the "firewall"), a Search Console export and a list of client questions. It tests the audit and the content plan on a professional-services business, next to the plumber. Serve it with `python3 evals/serve_fixture.py harbor-street-tax`. The planted problems are in its `EXPECTED.md`.

## 2.4.3 (2026-12-01)

- **Review advice: ask every customer.** The full audit's fix template, its sample report and the README said to ask every "happy" or "satisfied" customer for a review. Asking for reviews is good practice and stays the recommendation, but Google's rules forbid asking only happy customers (review gating). The wording is now "ask every customer", matching the Google Business Profile Audit.

## 2.4.2 (2026-11-30)

- **Fix: false results on sites that reject outdated browsers.** The crawler check sent a two-year-old Chrome version (131) in its normal-browser request and in its Googlebot and bingbot strings. Some firewalls reject an outdated Chrome as a fake browser, so on those sites the browser comparison failed and every live result was lost. The script now uses the current stable Chrome (`CHROME_VERSION`, 159), which Google says its crawler tracks. OAI-SearchBot keeps the exact string OpenAI publishes. A test checks the versions match, and another reproduces a firewall that rejects old Chrome.
- **A failed browser request no longer hides every result.** Each bot keeps its own result. The summary reports `baseline_failed` first, bots that got the real page count as allowed, blocks are marked "not comparable" and never reported as AI blocks, and robots.txt results still count.
- **The AI Bot Analyzer** web tool now tests the same 13 bots as the skill, sorted by job. The bot access check's report says so.

## 2.4.1 (2026-11-30)

- **Generic usage examples.** The README's example requests now use placeholders (`[business type]`, `[location]`, `[business name]`, `[service]`) so they fit any kind of business. The sample reports keep their fictional plumber.
- **Codex starter prompts** no longer contain a sample website or business, so each skill asks for your own instead of checking the example.

## 2.4.0 (2026-11-30)

All five planned skills are now in the pack.

- **New skill: `ai-content-plan`.** Plans what a business should publish or improve next from its own evidence: customers' real questions, Google Search Console data, the pages it already has and earlier audits. Decides for each topic whether to update a page, merge pages, add a section, write a new page or article, or skip it, and fits the result to the team's capacity. Gives a 90-day plan, a brief per piece (angle, outline, facts the owner must supply, links, newsletter and social reuse), a living `content-plan.md` in the business folder, and a "not recommended" list. Follows Google's spam policies: no doorway town pages, no scaled content, no word counts, no date changes without real updates (`references/content-rules.md`, checked 2026-11-30).
- **`gsc_summary.py`:** reads a Search Console CSV export (the zip, the folder, or `Queries.csv`, `Pages.csv` and `Filters.csv`) and lists top searches, searches at positions 5-20, question and price searches, the share of searches for the business's own name, and top pages. Notes when the export hit Search Console's 1,000-row limit.
- The fixture gains a fictional Search Console export. Trigger evals cover all five skills with cross-skill checks (75 cases).

## 2.3.0 (2026-11-30)

- **New skill: `ai-page-optimizer`.** Improves one page (a service page, the homepage, a location or about page) following Google's own guidance for its AI features, not AI tricks. Checks that the page can be indexed and reached by AI search bots, the title and meta description, an opening that says who, what and where, specifics only the business can give, how pricing works, proof, the next step, links and structured data. Gives the top 5 changes, drop-in rewrites, answers to customers' real questions, questions for the owner, and a corrected JSON-LD block using current schema.org types. It can apply the edits in the site's own code after showing them. Google's guidance is in `references/page-rules.md` (checked 2026-11-30).
- **`gbp-audit`: Google's statement on AI.** Google's guide to its generative AI features says Business Profiles can help a business be visible in AI responses. The skill, report and README now say so, without promising how.
- **`gbp-audit`: "Found on the website along the way"**, an optional report section for problems a customer would hit after clicking through from the profile (broken booking links, placeholder text, an old name).
- **Crawler check: better test page.** When it picks an inner page to test, it now skips privacy, terms and other legal pages if anything else is linked.
- Trigger evals cover four skills with cross-skill checks (60 cases). The fixture's drain cleaning page has 8 planted page problems.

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
