#!/usr/bin/env python3
"""Copy shared files into each skill that uses them.

Skills must be self-contained: installers such as `npx skills` and Codex copy
one skill folder at a time, so a skill can't read files from a sibling folder.
The canonical copy of every shared file lives in `shared/`. This script copies
it, byte for byte, to the same relative path inside each skill listed below.

    python3 tools/sync_shared.py          # copy shared files into the skills
    python3 tools/sync_shared.py --check  # report drift, exit 1 if any

Edit files in `shared/`, never the copies inside `skills/`. The test suite runs
the check, so a stale copy fails the tests.
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARED = ROOT / "shared"
SKILLS = ROOT / "skills"

# Shared file (relative to shared/) -> skills that get a copy at the same relative path.
USES = {
    "scripts/check_ai_access.py": ["ai-visibility-audit", "ai-bot-access-check", "gbp-audit", "ai-page-optimizer", "ai-content-plan"],
    "scripts/scan_site.py": ["ai-visibility-audit", "gbp-audit", "ai-page-optimizer", "ai-content-plan"],
    "references/crawlers.md": ["ai-visibility-audit", "ai-bot-access-check", "ai-page-optimizer"],
    "references/access-results.md": ["ai-visibility-audit", "ai-bot-access-check", "ai-page-optimizer"],
    "references/business-folder.md": ["ai-visibility-audit", "ai-bot-access-check", "gbp-audit", "ai-page-optimizer", "ai-content-plan"],
}


def pairs():
    for rel, skills in USES.items():
        src = SHARED / rel
        for skill in skills:
            yield src, SKILLS / skill / rel


def drift():
    """Return a list of human-readable problems; empty means in sync."""
    problems = []
    for rel in USES:
        if not (SHARED / rel).is_file():
            problems.append(f"missing canonical file: shared/{rel}")
    for skill in {s for skills in USES.values() for s in skills}:
        if not (SKILLS / skill / "SKILL.md").is_file():
            problems.append(f"unknown skill in USES: {skill}")
    for src, dst in pairs():
        if not src.is_file():
            continue
        if not dst.is_file():
            problems.append(f"missing copy: {dst.relative_to(ROOT)}")
        elif dst.read_bytes() != src.read_bytes():
            problems.append(f"out of date: {dst.relative_to(ROOT)} (edit shared/, then run tools/sync_shared.py)")
    return problems


def sync():
    for src, dst in pairs():
        dst.parent.mkdir(parents=True, exist_ok=True)
        if not dst.is_file() or dst.read_bytes() != src.read_bytes():
            dst.write_bytes(src.read_bytes())
            dst.chmod(src.stat().st_mode)
            print(f"updated {dst.relative_to(ROOT)}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="report drift without changing files")
    args = ap.parse_args(argv)
    if not args.check:
        sync()
    problems = drift()
    for p in problems:
        print(p)
    if problems:
        return 1
    print("shared files in sync")
    return 0


if __name__ == "__main__":
    sys.exit(main())
