# Measurements

[Back to the README](../README.md) · **English** · [繁體中文](../docs/zh-TW/evals.md)

These ask real AIs and use your plans, so they do not run with the offline tests. Everything here was run on one Mac on 2026-12-28.

## Does another vendor find more than a second new session of the same one?

Hardly, when the mistakes can be checked against the text or its source. One new session already found almost all of them, so a second review had little left to find, whoever did it.

Claude Opus 5.6, GPT-6.3 Astra and Gemini 4 Neon each reviewed the same pieces in two separate sessions, with the request that `review --kind content` sends. We had planted mistakes in most of the pieces, and counted how many one review found and how many two found between them.

| Pieces | Planted | Claude | GPT | Gemini | Two sessions of one vendor | One session each of two vendors |
| --- | --- | --- | --- | --- | --- | --- |
| 21 short texts, 3 of them without a mistake | 50 | 50 and 50 | 48 and 49 | 50 and 49 | 49.7 on average | 49.9 on average |
| 3 reports on 32 library branches, about 14 KB each | 48 | 48 and 48 | 48 and 48 | not run | 48 | 48 |
| The same 3 reports at the lowest effort | 48 | 48 and 48 | 48 and 48 | not run | 48 | 48 |
| 3 reports on 96 library branches, about 41 KB each | 144 | 144 and 144 | 144 and 144 | not run | 144 | 144 |

- **Where two reviews still missed something:** in 2 of the 15 possible pairs. Both GPT sessions overlooked a wrong total, and one GPT and one Gemini session overlooked the same wrong conclusion. So reviewers can share a blind spot, within one vendor and across two.
- **The wrong total** came up again and again. In two earlier runs of the same text, GPT missed it three times out of four and Claude never did. It is one case, so it does not say how often that happens.
- **False alarms:** of the 18 reviews of texts without a mistake, one asked for a change. In the long reports nobody called a correct figure wrong.
- **What follows from this:** for checking a finished piece, one new session is a good start. The rule that a reviewer comes from another vendor is a precaution. These numbers do not prove that it helps.
- **What stays open:** the mistakes were planted by hand or by a program. The ones an AI makes itself may be harder to see, most of all for the same model. Gemini only did the short texts, to save quota.

A review gets credit when one of its points matches the pattern for that mistake. In the long reports, the point has to name the branch and the wrong or the right figure. The replies behind every miss in the short texts were read as well, and two patterns that turned out too narrow were widened. The replies behind the table are in [results](results).

## Does an everyday request open the skill?

Each of [20 questions](triggers.json) went to a new session in a folder with nothing but this skill in it. Eleven should open it. Nine only look similar and should not.

| | Opened when it should | Left closed when it should |
| --- | --- | --- |
| Claude Opus 5.6 | 10 of 11 | 9 of 9 |
| GPT-6.3 Astra | 10 of 11 | 9 of 9 |

Claude missed the request to "find a few more people" to think along. GPT missed the one that asks for GPT, which it can answer itself.

## Run them yourself

```sh
python3 evals/run.py --score evals/results/short.json
python3 evals/run.py --peers claude,codex,gemini --out results.json
python3 evals/run.py --long 1,2,3 --out results.json
python3 evals/run.py --long 1,2,3 --effort low --out results.json
python3 evals/run.py --long 4,5,6 --branches 96 --out results.json
python3 evals/triggers.py claude
```

The first command counts the stored replies again and sends nothing. The short texts and their answers are in [cases.json](cases.json), and [long_reports.py](long_reports.py) builds the long ones. An offline test works out every figure again to make sure that the answers are right.
