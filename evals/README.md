# Evals

Two kinds of checks live here. All businesses and domains are fictional (`.example` domains are reserved and never resolve).

## Trigger evals (`claude plugin eval`)

One folder per skill, one case per folder: `evals/<skill>/<case>/prompt.md` plus `graders/`. A case either **should** trigger its skill (grader `skill-fired`) or **should not** (grader `skill-not-fired`). Cases are tagged `trigger`, the skill name, and `positive` or `negative`.

Run them from the repo root. Each run is a real Claude session, so it costs a little (about $1.40 for all audit cases, once each):

```bash
claude plugin eval . --tag trigger --runs 1 --ablation none --no-publish
```

- `--ablation none` skips the comparison run without the plugin. A skill can't fire when it isn't installed, so that run tells you nothing for trigger checks.
- `--no-publish` keeps the HTML report on your computer.
- Use `--tag <skill-name>` for one skill, or `--case <name>` for a single case.
- Results go to `evals/results/`, which git ignores.

When you add a skill, add positive cases (the ways real users ask for it) and negative cases. Include near-misses: requests that belong to a neighbouring skill in this pack, or to a similar skill in another popular pack.

## Fixture sites (end-to-end checks)

`fixtures/<name>/` holds a fictional business website with planted problems:

- `site/`: the pages
- `fixture.json`: business details and which user agents the pretend firewall blocks
- `EXPECTED.md`: every planted problem, which skill should catch it, and the things that look like problems but aren't

Serve one on this computer:

```bash
python3 evals/serve_fixture.py oakline-plumbing
```

Then ask your agent to run a skill against `http://127.0.0.1:8765/` and compare its report with `EXPECTED.md`. `tests/test_fixture_site.py` checks automatically that the shared scripts still detect the planted problems.
