"""Keeps the documents in step with each other and with the script, so that nobody has to compare them by hand."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/multi-ai-collab"
CHINESE = ROOT / "docs/zh-TW"
PAIRS = [
    (ROOT / "README.md", ROOT / "README.zh-TW.md"),
    (ROOT / "docs/DETAILS.md", CHINESE / "DETAILS.md"),
    (ROOT / "docs/CREDITS.md", CHINESE / "CREDITS.md"),
    (ROOT / "evals/README.md", CHINESE / "evals.md"),
    (SKILL / "SKILL.md", CHINESE / "SKILL.md"),
    *((SKILL / f"references/{n}.md", CHINESE / f"references/{n}.md") for n in ("evidence", "models", "review")),
    (SKILL / "references/troubleshooting.md", CHINESE / "references/troubleshooting.md"),
]


def read(path):
    return path.read_text(encoding="utf-8")


def rows(path):
    """The lines that carry content, without front matter, code blocks and the note that a page is a translation."""
    text = re.sub(r"\A---\n.*?\n---\n", "", read(path), flags=re.S)
    text = re.sub(r"^ *```.*?^ *```$", "", text, flags=re.S | re.M)
    skip = r"\s*$|\|[\s:|-]+$|> 這是中文|\[?.*English.*繁體中文|\[English\]"
    return [line for line in text.split("\n") if not re.match(skip, line)]


def anchors(path):
    """The names GitHub gives to the headings of a page."""
    titles = re.findall(r"^#+ (.+)$", re.sub(r"```.*?```", "", read(path), flags=re.S), re.M)
    return {re.sub(r"[^\w\- ]", "", re.sub(r"`", "", t).lower()).replace(" ", "-") for t in titles}


class Documents(unittest.TestCase):
    def test_both_languages_have_the_same_lines_links_and_codes(self):
        for english, chinese in PAIRS:
            a, b = rows(english), rows(chinese)
            self.assertEqual(len(a), len(b), f"{english.name}: one language has lines the other does not")
            for one, two in zip(a, b):
                for what, pattern in (
                    ("links", r"\]\((https?:[^)]*)\)"),
                    ("evidence codes", r"\[([A-Z]\d+)\]"),
                    ("options", r"`(--[a-z-]+)"),
                    ("long numbers", r"(?<![\w.,-])(\d{1,3}(?:,\d{3})+|\d+\.\d+)(?![\w.]*\d)"),
                ):
                    found = [sorted(re.findall(pattern, x)) for x in (one, two)]
                    self.assertEqual(*found, f"{what} differ in {english.name}: {two[:80]}")

    def test_every_evidence_code_exists_and_is_used(self):
        evidence = read(SKILL / "references/evidence.md")
        defined = re.findall(r"^(?:- )?\*\*([A-Z]\d+)\*\*", evidence, re.M)
        self.assertEqual(len(defined), len(set(defined)))
        for letter in {c[0] for c in defined}:
            numbers = sorted(int(c[1:]) for c in defined if c[0] == letter)
            self.assertEqual(numbers, list(range(1, len(numbers) + 1)), f"{letter} skips a number")
        used = set(re.findall(r"\[(?:evidence )?([A-Z]\d+)\]", read(SKILL / "references/models.md")))
        self.assertEqual(set(defined) - used, set(), "nothing refers to these, so leave them out")
        self.assertEqual(used - set(defined), set())

    def test_links_inside_the_repository_lead_somewhere(self):
        for page in [*ROOT.glob("*.md"), *ROOT.glob("docs/**/*.md"), *ROOT.glob("evals/*.md"), *SKILL.rglob("*.md")]:
            for target in re.findall(r"\]\((?!https?:)([^)\s]+)\)", read(page)):
                name, _, heading = target.partition("#")
                file = (page.parent / name).resolve() if name else page
                self.assertTrue(file.exists(), f"{page.name} -> {target}")
                if heading:
                    self.assertIn(heading, anchors(file), f"{page.name} -> {target}")

    def test_the_version_is_the_same_everywhere(self):
        version = re.search(r'^VERSION = "(.+)"$', read(SKILL / "scripts/collab.py"), re.M)[1]
        self.assertEqual(re.search(r"^## (\S+)", read(ROOT / "CHANGELOG.md"), re.M)[1], version)
        self.assertEqual(re.search(r'^  version: "(.+)"$', read(SKILL / "SKILL.md"), re.M)[1], version)
        for page in [ROOT / "README.md", ROOT / "README.zh-TW.md", ROOT / "docs/DETAILS.md", CHINESE / "DETAILS.md"]:
            installs = re.findall(
                r"(?:Install this skill|請安裝這個技能|npx skills add).*?multi-ai-collab(\S*)", read(page)
            )
            self.assertEqual(set(installs), {f"/tree/v{version}"}, page.name)

    def test_the_default_models_are_the_ones_described(self):
        table = read(SKILL / "references/models.md")
        for peer in json.loads(read(SKILL / "scripts/peers.json"))["peers"].values():
            words = re.sub(r"(\d)-(\d)", r"\1.\2", peer["model"]).split("-")
            self.assertRegex(table, "(?i)" + "[- ]".join(map(re.escape, words)), peer["model"])
            self.assertTrue(peer["tested"])

    def test_the_trigger_questions_can_be_used(self):
        questions = json.loads(read(ROOT / "evals/triggers.json"))
        self.assertEqual({type(q["should_trigger"]) for q in questions}, {bool})
        self.assertEqual(len({q["query"] for q in questions}), len(questions))
        yes = sum(q["should_trigger"] for q in questions)
        self.assertIn(
            f"include {yes} that should select the skill and {len(questions) - yes} near",
            read(ROOT / "docs/CREDITS.md"),
        )


if __name__ == "__main__":
    unittest.main()
