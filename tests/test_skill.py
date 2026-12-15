from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "demand-before-dashboard" / "SKILL.md"
A3 = ROOT / "skills" / "demand-before-dashboard" / "references" / "a3-template.md"
README = ROOT / "README.md"

DESC_KEYWORDS = [
    "report",
    "dashboard",
    "Power BI",
    "Excel",
    "visibility",
    "IT",
    "pack",
    "scorecard",
]
DESC_WORKFLOW_LEAKS = ["four questions", "ask in order", "then a verdict"]
A3_FIELDS = [
    "Problem / gap:",
    "Decision (what changes in the work):",
    "Owner (named):",
    "Action on red:",
    "Cadence (where this lives in the calendar):",
    "CTQ (one sentence):",
    "Operational definition (metric, source, grain, window):",
    "Why an existing report is not enough:",
    "Alternative considered (alert / standard work / kill / reuse):",
]
BODY_NEEDLES = [
    "Iron law",
    "No report spec, DAX, mock dashboard",
    "At most four questions",
    "**Decision.**",
    "**Owner.**",
    "**Cadence.**",
    "**Failure mode.**",
    "**Proceed**",
    "**Stop**",
    "overproduction",
    "overprocessing",
    "andon",
    "just do it anyway",
    "SOX",
    "muda",
    "What was Q3 revenue?",
    "one-off",
    "Just a quick dashboard.",
    "VP asked.",
    "We need visibility / alignment.",
    "IT will decide if it's useful.",
    "Everyone has this pack.",
    "We'll know once we see the data.",
    "Build a mock so we can discuss.",
    "It's only AI tokens.",
    "This skill is slowing us down.",
    "Red flags",
    "one per message",
    "Never offer example answers",
    "in their own words",
    "Hard rules",
    "No options, ever.",
    "Visibility is a Stop, not an answer.",
    "Only the four questions.",
    "They want to see the numbers.",
    "Example: visibility answer",
]
README_NEEDLES = [
    "Decision",
    "Owner",
    "Cadence",
    "Failure mode",
    "overproduction",
    "Kaizen",
    "Define before Measure",
    "SKILL.md",
    "npx skills add thhdaniel/demand-before-dashboard",
]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise AssertionError("SKILL.md must start with YAML frontmatter ---")
    rest = text[4:]
    end = rest.find("\n---\n")
    if end < 0:
        raise AssertionError("unclosed frontmatter")
    raw, body = rest[:end], rest[end + 5 :]
    data: dict[str, str] = {}
    key = None
    for line in raw.splitlines():
        if not line.strip():
            continue
        if key and (line.startswith("  ") or line.startswith("\t")):
            data[key] += " " + line.strip()
            continue
        k, sep, val = line.partition(":")
        if not sep:
            raise AssertionError(f"bad frontmatter line: {line!r}")
        key = k.strip()
        data[key] = val.strip().strip('"').strip("'")
    return data, body


class SkillFormatTests(unittest.TestCase):
    def setUp(self) -> None:
        self.assertTrue(SKILL.is_file(), f"missing {SKILL}")
        self.text = SKILL.read_text(encoding="utf-8")
        self.meta, self.body = parse_frontmatter(self.text)

    def test_name_matches_directory_and_spec(self) -> None:
        name = self.meta.get("name", "")
        self.assertEqual(name, "demand-before-dashboard")
        self.assertEqual(SKILL.parent.name, name)
        self.assertLessEqual(len(name), 64)
        self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

    def test_description_triggers_without_workflow_leak(self) -> None:
        desc = self.meta.get("description", "")
        self.assertTrue(desc.startswith("Use when"), desc)
        self.assertGreaterEqual(len(desc), 1)
        self.assertLessEqual(len(desc), 1024)
        lower = desc.lower()
        for kw in DESC_KEYWORDS:
            self.assertIn(kw.lower(), lower, f"description missing {kw!r}")
        for leak in DESC_WORKFLOW_LEAKS:
            self.assertNotIn(leak.lower(), lower, f"description leaks workflow: {leak!r}")

    def test_license_field(self) -> None:
        self.assertEqual(self.meta.get("license"), "MIT")

    def test_skill_md_under_500_lines(self) -> None:
        self.assertLessEqual(self.text.count("\n") + 1, 500)

    def test_body_has_gate_and_rationalizations(self) -> None:
        for needle in BODY_NEEDLES:
            self.assertIn(needle, self.body, f"SKILL.md body missing {needle!r}")

    def test_inline_a3_and_file_match_fields(self) -> None:
        self.assertTrue(A3.is_file(), f"missing {A3}")
        a3 = A3.read_text(encoding="utf-8")
        for field in A3_FIELDS:
            self.assertIn(field, self.body)
            self.assertIn(field, a3)
        self.assertIn("references/a3-template.md", self.body)

    def test_readme_is_forwardable(self) -> None:
        self.assertTrue(README.is_file(), f"missing {README}")
        readme = README.read_text(encoding="utf-8")
        for needle in README_NEEDLES:
            self.assertIn(needle, readme, f"README missing {needle!r}")


if __name__ == "__main__":
    unittest.main()
