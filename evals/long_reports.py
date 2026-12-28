# SPDX-License-Identifier: Apache-2.0
"""Long reports that are right except for a few planted mistakes. The same seed always gives the same report."""

import random

SIDES = ["North", "South", "East", "West", "Upper", "Lower"]
TOWNS = "Alder Birch Cedar Dover Elm Fern Grove Hazel Iris Juniper Kelso Linden Maple Norton Olive Poplar"
MONTHS = ["January", "February", "March", "April", "May", "June"]
DAYS = 181  # January to June 2026
KINDS = ("total", "share", "average", "rank", "change", "busiest month", "age", "list")
BRANCH = """## {name}

The branch opened in {opened}, so it turned {age} in 2026.

| January | February | March | April | May | June | Total |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| {months} | {total} |

That is {share} of all visits and {average} a day over the 181 days. The busiest month was {busiest month}.
June was {change} on January. By total visits the branch ranks number {rank}."""


def change(first, last, base):
    return f"{'up' if last > first else 'down'} {abs(last - first) / base:.0%}"


def build(seed, branches=32):
    """A report on 32 to 96 library branches, half of them with one planted mistake.

    The monthly figures are right, and every other figure can be worked out from them.
    """
    rng = random.Random(seed)
    names = [f"{side} {town}" for town in TOWNS.split() for side in SIDES[: branches // 16]]
    rng.shuffle(names)
    visits, total = {}, {}
    while len(set(total.values())) < len(names) or any(len(set(v)) < 6 for v in visits.values()):  # a tie is debatable
        visits = {name: rng.sample(range(900, 2600), 6) for name in names}
        for v in visits.values():  # far enough apart for a percentage of the wrong month to be a different number
            v[5] = round(v[0] * rng.choice([rng.uniform(0.5, 0.8), rng.uniform(1.25, 1.8)]))
        total = {name: sum(v) for name, v in visits.items()}
    everyone = sum(total.values())
    ranking = sorted(names, key=total.get, reverse=True)
    planted = dict(zip(rng.sample(names, len(names) // 2), KINDS * len(names)))

    parts, final_list, errors = [], [], []
    for name in names:
        v, opened, rank = visits[name], rng.randrange(1931, 2009), ranking.index(name) + 1
        high, second = sorted(range(6), key=v.__getitem__, reverse=True)[:2]
        shown = {
            "total": f"{total[name]:,}",
            "share": f"{total[name] / everyone:.1%}",
            "average": f"{total[name] / DAYS:.1f}",
            "rank": f"{rank}",
            "change": change(v[0], v[5], v[0]),
            "busiest month": MONTHS[high],
            "age": f"{2026 - opened}",
            "list": f"{total[name]:,}",
        }
        wrong = {
            "total": f"{total[name] + rng.choice([-90, 90]):,}",
            "share": f"{total[name] / everyone + 0.009:.1%}",
            "average": f"{total[name] / (DAYS - 1):.1f}",
            "rank": f"{rank + 1 if rank < len(names) else rank - 1}",
            "change": change(v[0], v[5], v[5]),
            "busiest month": MONTHS[second],
            "age": f"{2026 - opened + 1}",
            "list": f"{total[name] + rng.choice([-200, 300]):,}",
        }
        kind = planted.get(name)
        if kind:
            right, shown[kind] = shown[kind], wrong[kind]
            errors.append({"level": kind, "what": f"{name}: the {kind} is {right}, not {wrong[kind]}"})
            number = "|".join(x.replace(",", "").split()[-1] for x in (right, wrong[kind]))
            errors[-1]["match"] = rf"(?s)(?=.*{name}).*(?<![\d.])({number})(?!\d|\.\d)"
        parts.append(BRANCH.format(name=name, opened=opened, months=" | ".join(f"{x:,}" for x in v), **shown))
        final_list.append(f"- {name}: {shown['list']}")
    return {
        "name": f"long report {seed} on {len(names)} branches",
        "task": "A report for a library board. Every figure must agree with the monthly figures in the tables.",
        "source": "The monthly figures in the tables are correct. January to June 2026 has 181 days.",
        "work": "\n\n".join(
            ["# Visits to the branches, January to June 2026", *parts, "## All branches"]
            + [f"Together the {len(names)} branches had {everyone:,} visits.", "\n".join(final_list)]
        ),
        "errors": errors,
    }
