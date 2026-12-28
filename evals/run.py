#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Does a second vendor find more than a second new session of the same one?

  python3 evals/run.py --out results.json                 the short pieces in cases.json
  python3 evals/run.py --long 1,2,3 --out results.json    long reports, built from these seeds by long_reports.py
  python3 evals/run.py --score results.json               count again without sending anything

The first two use real quota: two calls per piece and vendor.
"""

import argparse
import itertools
import json
import re
import statistics
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "skills/multi-ai-collab/scripts"))
import collab  # noqa: E402
import long_reports  # noqa: E402

SHORT = {case["name"]: case for case in json.loads((HERE / "cases.json").read_text(encoding="utf-8"))}


def piece(name):
    """The text and its planted mistakes. A long report is built again from the two numbers in its name."""
    return SHORT.get(name) or long_reports.build(*map(int, re.findall(r"\d+", name)))


def ask(job):
    """The same request as `collab.py review --kind content`, in a new session."""
    name, peer, session, effort = job
    case = piece(name)
    text = collab.heading("content", "the work", case["task"], [("facts", case["source"])])
    row = collab.call(peer, f"{text}\n<WORK>\n{case['work']}\n</WORK>", 900, effort=effort)
    out = {"case": name, "peer": peer, "session": session}
    out.update({k: row[k] for k in ("model", "effort", "seconds")})
    try:
        out["must_fix"] = collab.parse(row["reply"], "content")["must_fix"]
    except (KeyError, ValueError) as exc:
        out["failed"] = row.get("error") or str(exc)
    return out


def found(row):
    """Which planted mistakes a review names, and which of its points match none of them."""
    errors = piece(row["case"])["errors"]
    points = [re.sub(r"(?<=\d),(?=\d{3})", "", json.dumps(x, ensure_ascii=False)) for x in row["must_fix"]]
    hits = {i for i, e in enumerate(errors) if any(re.search(e["match"], p, re.I) for p in points)}
    return hits, [p for p in points if not any(re.search(e["match"], p, re.I) for e in errors)]


def score(rows):
    for row in rows:
        if "failed" in row:
            print(f"no result: {row['case']}, {row['peer']}: {row['failed'][:200]}")
    rows = [row for row in rows if "failed" not in row]
    planted = [
        (name, i, e) for name in dict.fromkeys(r["case"] for r in rows) for i, e in enumerate(piece(name)["errors"])
    ]
    by_review = {}
    for row in rows:
        hits, others = found(row)
        review = by_review.setdefault((row["peer"], row["session"]), {"hits": set(), "others": 0, "seconds": []})
        review["hits"] |= {(row["case"], i) for i in hits}
        review["others"] += len(others)
        review["seconds"].append(row["seconds"])

    def levels(hits):
        count = {}
        for name, i, e in planted:
            got, of = count.get(e["level"], (0, 0))
            count[e["level"]] = (got + ((name, i) in hits), of + 1)
        return ", ".join(f"{level} {got}/{of}" for level, (got, of) in count.items())

    print(f"{len(planted)} planted mistakes in {len({r['case'] for r in rows})} pieces\n")
    for (peer, session), r in sorted(by_review.items()):
        print(f"{peer} {session}: found {len(r['hits'])} ({levels(r['hits'])})")
        print(f"  other points {r['others']}, seconds per piece {min(r['seconds'])} to {max(r['seconds'])}")
    print()
    same, across = [], []
    for a, b in itertools.combinations(sorted(by_review), 2):
        both = len(by_review[a]["hits"] | by_review[b]["hits"])
        (same if a[0] == b[0] else across).append(both)
        print(f"{a[0]} {a[1]} and {b[0]} {b[1]} together: {both}")
    print()
    for label, counts in (("two sessions of one vendor", same), ("one session each of two vendors", across)):
        if counts:
            print(f"{label}: {statistics.mean(counts):.1f} of {len(planted)} on average")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--peers", default="claude,codex")
    ap.add_argument("--long", metavar="SEEDS")
    ap.add_argument("--branches", type=int, default=32, help="size of a long report: 32, 48, 64, 80 or 96")
    ap.add_argument("--effort", help="the same level for everyone instead of the default")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--score", type=Path)
    args = ap.parse_args()
    if args.score:
        return score(json.loads(args.score.read_text(encoding="utf-8")))
    names = [f"long report {n} on {args.branches} branches" for n in args.long.split(",")] if args.long else list(SHORT)
    with ThreadPoolExecutor(8) as pool:
        rows = list(pool.map(ask, itertools.product(names, args.peers.split(","), (1, 2), [args.effort])))
    if args.out:
        args.out.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return score(rows)


if __name__ == "__main__":
    main()
