"""Repo checks: skill frontmatter follows the Agent Skills spec, discovery is clean, copies match."""
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SKILLS = os.path.join(ROOT, "skills")
EXPECTED_SKILLS = [
    "animate-expo",
    "choreograph",
    "daily-log",
    "daily-log-setup",
    "domain-vocabulary",
    "emil-design-eng",
    "frontend-design",
    "gestures",
    "hallmark",
    "improve-animations",
    "mobile-native",
    "ui-ux-pro-max",
    "visual-motion-vocabulary",
    "wiki-synthesis",
]
VENDORED_DESIGN_SKILLS = [
    "animate-expo",
    "choreograph",
    "emil-design-eng",
    "frontend-design",
    "gestures",
    "hallmark",
    "improve-animations",
    "mobile-native",
    "ui-ux-pro-max",
]
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def frontmatter(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    assert text.startswith("---\n"), "%s: frontmatter must start on line 1" % path
    end = text.index("\n---\n", 4)
    return text[4:end], text[end + 5:]


def check_yaml_scalars(fm, path):
    try:
        import yaml
    except ImportError:
        yaml = None
    if yaml is not None:
        parsed = yaml.safe_load(fm)
        assert isinstance(parsed, dict), "%s: frontmatter must parse as a YAML mapping" % path
        return
    in_block = False
    for idx, line in enumerate(fm.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if in_block:
            if line.startswith((" ", "\t")):
                continue
            in_block = False
        m = re.match(r"^[A-Za-z0-9_.-]+:\s*(.*)$", line)
        if not m:
            continue
        val = m.group(1).strip()
        if not val or val in (">", ">-", "|", "|-"):
            in_block = True
            continue
        if not ((val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'"))):
            assert ": " not in val, "%s:%d: unquoted YAML scalar contains ': ' (%s)" % (path, idx, val[:60])


class SkillSpecTests(unittest.TestCase):
    def skill_dirs(self):
        return sorted(d for d in os.listdir(SKILLS) if os.path.isdir(os.path.join(SKILLS, d)))

    def test_expected_skills_exist(self):
        self.assertEqual(self.skill_dirs(), EXPECTED_SKILLS)

    def test_frontmatter_follows_spec(self):
        for d in self.skill_dirs():
            skill_path = os.path.join(SKILLS, d, "SKILL.md")
            fm, body = frontmatter(skill_path)
            check_yaml_scalars(fm, skill_path)
            name = re.search(r"^name:\s*(\S+)\s*$", fm, re.M).group(1)
            self.assertEqual(name, d, "name must match the folder")
            self.assertLessEqual(len(name), 64)
            self.assertRegex(name, NAME_RE)
            m = re.search(r"^description:\s*>-?\n((?:  .*\n?)+)|^description:\s*(.+)$", fm, re.M)
            desc = " ".join((m.group(1) or m.group(2)).split())
            self.assertTrue(0 < len(desc) <= 1024, "description length %d" % len(desc))
            comp = re.search(r"^compatibility:\s*(.+)$", fm, re.M)
            if comp:
                self.assertLessEqual(len(comp.group(1)), 500)
            self.assertIsNone(re.search(r"^(allowed-tools|hooks):", fm, re.M), "%s must not declare allowed-tools or hooks" % d)
            self.assertLess(len(body.splitlines()), 500)

    def test_vendored_design_skills_have_provenance_and_markdown_only(self):
        forbidden = re.compile(
            r"(npx expo install|easing\.dev|easings\.co|fonts\.googleapis\.com|api\.fontshare\.com)",
            re.I,
        )
        for s in VENDORED_DESIGN_SKILLS:
            skill_dir = os.path.join(SKILLS, s)
            self.assertTrue(os.path.isfile(os.path.join(skill_dir, "SOURCE.md")), "%s missing SOURCE.md" % s)
            has_license = any(os.path.isfile(os.path.join(skill_dir, name)) for name in ("LICENSE", "LICENSE.txt"))
            self.assertTrue(has_license, "%s missing LICENSE or LICENSE.txt" % s)
            for dirpath, _, files in os.walk(skill_dir):
                for f in files:
                    p = os.path.join(dirpath, f)
                    rel = os.path.relpath(p, skill_dir)
                    self.assertTrue(
                        f.endswith(".md") or f in ("LICENSE", "LICENSE.txt"),
                        "%s contains unexpected non-markdown file: %s" % (s, rel),
                    )
                    if f.endswith(".md") and f != "SOURCE.md":
                        with open(p, encoding="utf-8") as fh:
                            text = fh.read()
                        self.assertIsNone(
                            forbidden.search(text),
                            "%s/%s contains forbidden remote-fetch or package-install instruction" % (s, rel),
                        )
                        if s == "hallmark" and os.path.basename(dirpath) == "themes" and f != "README.md":
                            fm, _ = frontmatter(p)
                            check_yaml_scalars(fm, p)

    def test_hallmark_manual_review_contract_and_local_only_rules(self):
        hallmark_dir = os.path.join(SKILLS, "hallmark")
        with open(os.path.join(hallmark_dir, "SKILL.md"), encoding="utf-8") as fh:
            skill_text = fh.read()
        with open(os.path.join(hallmark_dir, "references/gates.md"), encoding="utf-8") as fh:
            gates_text = fh.read()
        for label, text in (("SKILL.md", skill_text), ("references/gates.md", gates_text)):
            for token in ("375 x 812", "1280 x 800", "1440 x 900", "1920 x 1080", "CSS source"):
                self.assertIn(token, text, "hallmark/%s missing manual review contract item: %s" % (label, token))
        self.assertNotIn("the library", skill_text)
        self.assertNotIn("or a URL means the page shows captures", gates_text)
        macro_dir = os.path.join(hallmark_dir, "references/macrostructures")
        for f in sorted(os.listdir(macro_dir)):
            if f.endswith(".md"):
                with open(os.path.join(macro_dir, f), encoding="utf-8") as fh:
                    self.assertNotIn("the library", fh.read(), "hallmark/references/macrostructures/%s still references dropped photo library" % f)

    def test_only_expected_skill_md_files_in_repo(self):
        found = []
        for dirpath, dirs, files in os.walk(ROOT):
            dirs[:] = [x for x in dirs if x != ".git"]
            if "SKILL.md" in files:
                found.append(os.path.relpath(dirpath, ROOT))
        self.assertEqual(sorted(found), [os.path.join("skills", s) for s in EXPECTED_SKILLS])

    def test_redact_copies_are_identical(self):
        with open(os.path.join(SKILLS, "daily-log/scripts/redact.py"), "rb") as fh:
            a = fh.read()
        with open(os.path.join(SKILLS, "wiki-synthesis/scripts/redact.py"), "rb") as fh:
            b = fh.read()
        self.assertEqual(a, b)

    def test_no_em_dashes_in_prose(self):
        bad = []
        for dirpath, dirs, files in os.walk(ROOT):
            dirs[:] = [x for x in dirs if x != ".git"]
            for f in files:
                if f.endswith((".md", ".yaml", ".txt", ".py")):
                    p = os.path.join(dirpath, f)
                    with open(p, encoding="utf-8") as fh:
                        if "\u2014" in fh.read():
                            bad.append(os.path.relpath(p, ROOT))
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
