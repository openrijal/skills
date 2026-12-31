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


class SkillSpecTests(unittest.TestCase):
    def skill_dirs(self):
        return sorted(d for d in os.listdir(SKILLS) if os.path.isdir(os.path.join(SKILLS, d)))

    def test_expected_skills_exist(self):
        self.assertEqual(self.skill_dirs(), EXPECTED_SKILLS)

    def test_frontmatter_follows_spec(self):
        for d in self.skill_dirs():
            fm, body = frontmatter(os.path.join(SKILLS, d, "SKILL.md"))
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
        for s in VENDORED_DESIGN_SKILLS:
            skill_dir = os.path.join(SKILLS, s)
            self.assertTrue(os.path.isfile(os.path.join(skill_dir, "SOURCE.md")), "%s missing SOURCE.md" % s)
            has_license = any(os.path.isfile(os.path.join(skill_dir, name)) for name in ("LICENSE", "LICENSE.txt"))
            self.assertTrue(has_license, "%s missing LICENSE or LICENSE.txt" % s)
            for dirpath, _, files in os.walk(skill_dir):
                for f in files:
                    rel = os.path.relpath(os.path.join(dirpath, f), skill_dir)
                    self.assertTrue(
                        f.endswith(".md") or f in ("LICENSE", "LICENSE.txt"),
                        "%s contains unexpected non-markdown file: %s" % (s, rel),
                    )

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
