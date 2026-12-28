"""The answer keys of the evaluations have to be right, or what they measure means nothing. Sends nothing."""

import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
import long_reports
import run

MONTHS = ["January", "February", "March", "April", "May", "June"]
BRANCH = re.compile(
    r"in (\d+), so it turned (\d+) in.*That is ([\d.]+)% of all visits and ([\d.]+) a day.*month was (\w+)\."
    r"\nJune was (up|down) (\d+)% on.*number (\d+)\.",
    re.S,
)


def mistakes(work):
    """Every figure of a long report that does not follow from its monthly figures, found from the text alone."""
    *branches, end = re.split(r"^## ", work, flags=re.M)[1:]
    final = {name: int(n.replace(",", "")) for name, n in re.findall(r"^- (.+): ([\d,]+)$", end, re.M)}
    visits, said = {}, {}
    for text in branches:
        name = text.split("\n", 1)[0]
        cells = re.search(r"^\| (\d.+) \|$", text, re.M)[1].replace(",", "").split(" | ")
        *visits[name], total = (int(n) for n in cells)
        opened, age, share, average, busiest, way, change, rank = BRANCH.search(text).groups()
        said[name] = {
            "total": total,
            "share": float(share),
            "average": float(average),
            "busiest month": busiest,
            "change": int(change) * (1 if way == "up" else -1),
            "rank": int(rank),
            "age": int(age) + int(opened),
            "list": final[name],
        }
    totals = {name: sum(v) for name, v in visits.items()}
    assert f"had {sum(totals.values()):,} visits" in end
    wrong = set()
    for name, v in visits.items():
        true = {
            "total": totals[name],
            "share": round(100 * totals[name] / sum(totals.values()), 1),
            "average": round(totals[name] / 181, 1),
            "busiest month": MONTHS[v.index(max(v))],
            "change": round(100 * (v[5] - v[0]) / v[0]),
            "rank": 1 + sum(t > totals[name] for t in totals.values()),
            "age": 2026,
            "list": totals[name],
        }
        wrong |= {(name, kind) for kind, value in true.items() if said[name][kind] != value}
    return wrong


class AnswerKeys(unittest.TestCase):
    def test_a_long_report_is_wrong_exactly_where_the_key_says(self):
        for seed in range(1, 41):
            branches = 32 if seed % 4 else 96
            report = long_reports.build(seed, branches)
            key = {tuple(re.match(r"(.+): the (.+) is ", e["what"]).groups()) for e in report["errors"]}
            self.assertEqual((len(key), mistakes(report["work"])), (branches // 2, key), seed)

    def test_a_review_only_gets_credit_for_what_it_names(self):
        for name in [*run.SHORT, "long report 1 on 32 branches"]:
            for i, error in enumerate(run.piece(name)["errors"]):
                hits, _ = run.found({"case": name, "must_fix": [{"problem": error["what"]}]})
                self.assertIn(i, hits, error["what"])
            vague = {"case": name, "must_fix": [{"problem": "The introduction could be shorter."}]}
            self.assertEqual((run.found(vague)[0], len(run.found(vague)[1])), (set(), 1))
        # South Fern has a wrong total. Doubting its average instead earns nothing
        other = {
            "case": "long report 1 on 32 branches",
            "must_fix": [{"problem": "South Fern: the average should be 57.2"}],
        }
        self.assertEqual(run.found(other)[0], set())


if __name__ == "__main__":
    unittest.main()
