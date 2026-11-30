# Changelog

## 2.0.0 (2026-11-30)

The repository becomes **AI Visibility Skills**, a pack of skills. It was `ai-visibility-audit`. The old GitHub address redirects here.

- **New install names.** The Claude Code and Codex plugin is now `ai-visibility-skills`. If you installed version 1, uninstall `ai-visibility-audit@ai-visibility-audit` and install the pack (see the README). The skill itself keeps the name `ai-visibility-audit`.
- **Skills live in `skills/`.** Install one with `npx skills add jmedia65/ai-visibility-skills --skill ai-visibility-audit`, or install them all.
- **Codex plugin marketplace.** `codex plugin marketplace add jmedia65/ai-visibility-skills`.
- **Business folders.** The audit keeps each business's facts in `<business>/profile.md` and each run in `<business>/runs/<date>-ai-visibility-audit/`, so re-audits and the next skills don't ask the same questions again. Reports from version 1 in the working folder are still picked up for re-audit comparisons.
- **For contributors.** Shared scripts and references live in `shared/` and are copied into each skill by `tools/sync_shared.py`. Tests check that the copies are current and the manifests agree. Trigger evals for `claude plugin eval` live in `evals/`, with a fictional test site in `evals/fixtures/`.

## 1.0.0 (2026-11-27)

First release of the `ai-visibility-audit` skill.
