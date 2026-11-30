"""Repo-level checks: manifests agree, skills are well-formed, shared copies are current.

Run from the repo root:  python3 -m unittest discover tests
"""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import sync_shared  # noqa: E402

PACK = "ai-visibility-skills"


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    fields = {}
    for line in m.group(1).splitlines():
        if line and not line.startswith(" ") and ":" in line:
            key, value = line.split(":", 1)
            value = value.strip()
            if value.startswith('"'):
                value = json.loads(value)  # YAML double-quoted strings use the same escapes here
            fields[key.strip()] = value
    return fields


def unsafe_plain_values(path):
    """Top-level frontmatter values that strict YAML parsers (GitHub, many installers) reject.

    An unquoted value must not contain ': ' or ' #', and must not start with a YAML
    special character. Quote such values with double quotes."""
    text = path.read_text(encoding="utf-8")
    block = re.match(r"---\n(.*?)\n---\n", text, re.S).group(1)
    bad = []
    for line in block.splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s+(.+)$", line)
        if not m:
            continue
        value = m.group(2)
        if value.startswith(('"', "'")):
            continue
        if ": " in value or " #" in value or value[0] in "[]{}&*!|>%@`,":
            bad.append(m.group(1))
    return bad


class TestManifests(unittest.TestCase):
    def test_names_match(self):
        self.assertEqual(load(".claude-plugin/plugin.json")["name"], PACK)
        self.assertEqual(load(".codex-plugin/plugin.json")["name"], PACK)
        for rel in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
            mkt = load(rel)
            self.assertEqual(mkt["name"], PACK, rel)
            self.assertEqual([p["name"] for p in mkt["plugins"]], [PACK], rel)

    def test_one_version_everywhere(self):
        version = load(".claude-plugin/plugin.json")["version"]
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
        self.assertEqual(load(".codex-plugin/plugin.json")["version"], version)
        # Claude Code: set the version in plugin.json only, never also in the marketplace entry.
        for entry in load(".claude-plugin/marketplace.json")["plugins"]:
            self.assertNotIn("version", entry)
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        first = re.search(r"^## \[?(\d+\.\d+\.\d+)", changelog, re.M)
        self.assertIsNotNone(first, "CHANGELOG.md needs a '## x.y.z' heading")
        self.assertEqual(first.group(1), version, "latest CHANGELOG entry must match the plugin version")

    def test_codex_interface(self):
        ui = load(".codex-plugin/plugin.json")["interface"]
        for field in ("displayName", "shortDescription", "longDescription", "developerName", "category",
                      "capabilities", "composerIcon", "logo"):
            self.assertIn(field, ui)
        self.assertLessEqual(len(ui["displayName"]), 30)
        self.assertLessEqual(len(ui["shortDescription"]), 30)
        for field in ("composerIcon", "logo"):
            self.assertTrue(ui[field].startswith("./"))
            self.assertTrue((ROOT / ui[field]).is_file(), ui[field])

    def test_codex_policy(self):
        for p in load(".agents/plugins/marketplace.json")["plugins"]:
            self.assertIn(p["policy"]["installation"], {"AVAILABLE", "INSTALLED_BY_DEFAULT", "NOT_AVAILABLE"})
            self.assertIn("category", p)


class TestSkills(unittest.TestCase):
    def skill_dirs(self):
        dirs = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
        self.assertTrue(dirs, "no skills found")
        return dirs

    def test_frontmatter(self):
        for d in self.skill_dirs():
            fm = frontmatter(d / "SKILL.md")
            name, desc = fm.get("name", ""), fm.get("description", "")
            self.assertEqual(name, d.name, f"{d.name}: name must match folder")
            self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
            self.assertLessEqual(len(name), 64)
            self.assertTrue(desc, f"{d.name}: description missing")
            self.assertLessEqual(len(desc), 1024, f"{d.name}: description over 1024 characters")
            self.assertNotIn("version", fm, f"{d.name}: the pack version lives in the plugin manifests")

    def test_frontmatter_is_strict_yaml(self):
        for d in self.skill_dirs():
            self.assertEqual(unsafe_plain_values(d / "SKILL.md"), [],
                             f"{d.name}: quote these frontmatter values with double quotes")

    def test_codex_skill_display_name(self):
        # Without agents/openai.yaml, Codex labels a skill from its folder name ("Ai Visibility Audit").
        for d in self.skill_dirs():
            path = d / "agents" / "openai.yaml"
            self.assertTrue(path.is_file(), f"{d.name}: add agents/openai.yaml with interface.display_name")
            text = path.read_text(encoding="utf-8")
            m = re.search(r'^\s+display_name:\s*"([^"]+)"', text, re.M)
            self.assertIsNotNone(m, f"{d.name}: agents/openai.yaml needs interface.display_name")
            self.assertTrue(m.group(1)[:1].isupper(), f"{d.name}: display_name should be a title")

    def test_referenced_files_exist(self):
        for d in self.skill_dirs():
            text = (d / "SKILL.md").read_text(encoding="utf-8")
            for rel in set(re.findall(r"`((?:references|scripts|examples)/[\w./-]+)`", text)):
                self.assertTrue((d / rel).is_file(), f"{d.name}: SKILL.md mentions missing {rel}")

    def test_script_imports_resolve(self):
        # Each skill is installed on its own, so a script may only import the standard
        # library or another script in the same skill's scripts/ folder.
        stdlib = set(sys.stdlib_module_names)
        for d in self.skill_dirs():
            scripts = d / "scripts"
            if not scripts.is_dir():
                continue
            local = {p.stem for p in scripts.glob("*.py")}
            for py in scripts.glob("*.py"):
                text = py.read_text(encoding="utf-8")
                for mod in re.findall(r"^\s*(?:from|import)\s+([A-Za-z_]\w*)", text, re.M):
                    self.assertTrue(mod in stdlib or mod in local or mod == "__future__",
                                    f"{d.name}/scripts/{py.name} imports '{mod}', which isn't in the skill")

    def test_no_root_skill(self):
        # A SKILL.md at the root would make Claude Code load the repo as one skill.
        self.assertFalse((ROOT / "SKILL.md").exists())


class TestSharedCopies(unittest.TestCase):
    def test_in_sync(self):
        self.assertEqual(sync_shared.drift(), [])


if __name__ == "__main__":
    unittest.main()
