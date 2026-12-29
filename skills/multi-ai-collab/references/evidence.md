# Evidence

Read this only to check where a claim about a model or effort level comes from. This page was verified on 2026-12-28. It was compared with the vendors' documents again on 2026-12-29, when the entries about Fable 5.2 and some other figures were added. The second check did not repeat L12, and could not confirm `reasoning_effort.rs` in L1, the Antigravity version in L13 or the month of the Carbon methodology.

**Page numbers** are positions in the PDF file, not the numbers printed on the page. **Vendor-run** means the vendor tested its own model. **Independent** means the benchmark's operator or another organisation ran it. Scores from different setups cannot be compared directly.

## Sources

| Document | Covers | Date |
| --- | --- | --- |
| [GPT-6.3 Astra System Card](https://deploymentsafety.openai.com/gpt-6-3-astra/gpt-6-3-astra.pdf) | GPT-6.3 Astra | 2026-12-11 |
| [GPT-6.2 System Card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol/gpt-6-2-astra-sol.pdf) | GPT-6.2 Astra, GPT-6.2 Sol | 2026-11-17 |
| [Addendum to GPT-6 Astra System Card: GPT-6.1 Terra](https://deploymentsafety.openai.com/gpt-6-1-terra/gpt-6-1-terra.pdf) | GPT-6.1 Terra | 2026-10-26 |
| [GPT-6 Sol and GPT-6 Luna: October 2026 update](https://deploymentsafety.openai.com/gpt-6-october/gpt-6-october.pdf) | GPT-6 Sol, GPT-6 Luna | 2026-10-07 |
| [Addendum to GPT-6 Luna System Card: October 29, 2026 Update](https://deploymentsafety.openai.com/gpt-6-luna-october-28-2026-addendum/gpt-6-luna-october-28-2026-addendum.pdf) | GPT-6 Luna | 2026-10-29 |
| [Claude Fable 5.2 and Claude Mythos 5.2 System Card](https://www.anthropic.com/claude-fable-5-2-mythos-5-2-system-card) | Claude Fable 5.2 | 2026-11-09 |
| [Claude Opus 5.6 and Claude Sonnet 5.6 System Card](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card) | Claude Opus 5.6, Sonnet 5.6 | 2026-12-21 |
| [Claude Haiku 5.5 System Card](https://www.anthropic.com/claude-haiku-5-5-system-card) | Claude Haiku 5.5 | 2026-10-07 |
| [Gemini 4 Neon Model Card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf) | Gemini 4 Neon | 2026-11-18 |
| [Gemini 4 Carbon Model Card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf) | Gemini 4 Carbon | 2026-11-10 |
| [Gemini 4 Hydrogen Model Card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Hydrogen-Model-Card.pdf) | Gemini 4 Hydrogen | 2026-11-12 |
| [Gemini Helium Model Card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Helium-Model-Card.pdf) | Gemini Helium | 2026-12-18 |
| [Gemini 4 Neon Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf) | Gemini 4 Neon | 2026-11 |
| [Gemini 4 Carbon Safety Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf) | Gemini 4 Carbon | 2026-11 |
| [Gemini Helium Safety Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_helium_safety_report.pdf) | Gemini Helium | 2026-12 |
| [Gemini 4 Neon evaluation methodology](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf) | Gemini 4 Neon | 2026-11 |
| [Gemini 4 Carbon evaluation methodology](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_model_evaluation.pdf) | Gemini 4 Carbon | 2026-11 |
| [Gemini Helium evaluation methodology](https://storage.googleapis.com/deepmind-media/gemini/gemini_helium_model_evaluation.pdf) | Gemini Helium | 2026-12 |

Also used: the open source [Codex repository](https://github.com/openai/codex), Anthropic's [effort guide](https://platform.claude.com/docs/en/build-with-claude/effort) and Google's [Antigravity models](https://antigravity.google/docs/models/).

## What the vendors say

- **V1** OpenAI's [model page](https://learn.chatgpt.com/docs/models). "Where each model shines" covers GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra and Luna. "Additional models" covers GPT-6.2 Astra.
- **V2** Anthropic's [models overview](https://platform.claude.com/docs/en/models/overview), the line under each model's name in the "Latest models" table, covers Fable 5.2, Opus 5.6, Sonnet 5.6 and Haiku 5.5. The same page gives the API prices, $8 and $40 per million input and output tokens for Fable 5.2 against $4 and $20 for Opus 5.6, and suggests Opus 5.6 for most work. [Choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) calls Fable 5.2 the most capable model open to all customers.
- **V3** Google's model cards, "Benefit and Intended Usage": Neon page 5, Carbon page 6, Hydrogen page 6, Helium page 5.

## Effort levels

- **L1** The Codex model catalog and `reasoning_effort.rs` in its source: on GPT-6.3 Astra, 6.2 Astra, 6.2 Sol and 6.1 Terra, `ultra` is sent as `xhigh` with proactive subagents. `max` is the deepest single-agent level. `persistent` is a mode for long-running work.
- **L2** OpenAI's model page: Max gives a model more time on a single task. Ultra uses subagents to handle separate parts in parallel. Most tasks need neither.
- **L3** GPT-6 October update, page 2: capability limits are measured at maximum effort. GPT-6.3 Astra card, page 17: one biology test scored best below the maximum. Page 71: factual errors tend to fall as the model reasons longer. It repeated the error a user had reported 3.4% of the time at the highest standard level and 2.1% with up to 24 hours to respond. On four biology tests, 24-hour Persistent mode made no clear difference from a normal level: 0.5942 against 0.5990 (page 14), 0.4158 against 0.4318 (page 16), 0.4646 against 0.4560 (page 18) and, where lower is better, 11.9756 against 11.8718, which OpenAI calls indistinguishable (pages 20 to 21).
- **L4** ARC-AGI-3, independent, standard harness (Opus 5.6 card, page 256): GPT-6.3 Astra 83.0 at max and 73.4 at xhigh. Opus 5.6 81.4 and 86.6. Sonnet 5.6 63.7 and 70.7, on an earlier version. Fable 5.2 65.7 at max, 81.2 at xhigh on a version from before release, and 79.3 at high.
- **L5** AA Intelligence Index v5.1, independent (Opus 5.6 card, page 221): Opus 5.6 scored 65 at max and 62 at xhigh with 66% fewer output tokens. Sonnet 5.6 scored 59 and 57 with 53% fewer.
- **L6** FrontierCode 2.0, independent (Opus 5.6 card, page 223), which gives each model's best result across its effort levels: Opus 5.6 57.6 at xhigh, with all five levels between 55.7 and 57.6. Sonnet 5.6 52.1 at xhigh. Fable 5.2 50.2 at xhigh. Gemini 4 Neon 46.2 at high. At xhigh, Fable 5.2 cost $14.19 per task and Opus 5.6 $3.12.
- **L7** CursorBench 4.1, independent (Opus 5.6 card, pages 226 to 227): Opus 5.6 63.9 at max and 58.6 to 61.0 at other levels. Sonnet 5.6 58.9 at max and 48.5 to 57.0 at others. GPT-6.3 Astra 67.7 at max, Gemini 4 Neon 65.4 at xhigh and Fable 5.2 61.3 at max. At max, Opus 5.6 cost about a third as much per task as Fable 5.2. Anthropic estimated the Opus 5.6 cost, and Cursor reported the Fable 5.2 cost.
- **L8** GDPval-AA and AA-Briefcase, independent (Opus 5.6 card, page 250): Opus 5.6 1766 and 1758 at max, 1717 and 1702 at xhigh. Sonnet 5.6 1801 and 1733 at max, 1751 and 1666 at xhigh.
- **L9** Haiku 5.5 card, pages 131 and 133: GDPval-AA 1620 at max and 1277 at medium, independent. PhysicianBench 43.0 at max, 35.8 at xhigh and 31.6 at high, vendor-run.
- **L10** Anthropic's effort guide: `max` is the absolute maximum capability. For Sonnet 5.6, try `high` and `xhigh` first, because `max` can use many more tokens for no gain. For Fable 5.2, start with `high` and keep `max` for rare tasks, because it often brings only a small gain.
- **L11** Google's methodology: Neon is tested at its highest level by default (Neon methodology, page 2), with `high` used for FrontierCode (page 3). Hydrogen did better at `high` than `xhigh` on Agents' Last Exam and Video-MME-v2. GPT-6.1 Terra did better at `xhigh` than `max` on Agents' Last Exam (Helium methodology, page 3).
- **L12** A small test by this skill's author: GPT-6.3 Astra answered the same five routine questions twice at each of medium, high, xhigh and ultra. Every answer was correct. Average times were 69, 95, 119 and 148 seconds.
- **L13** Levels offered. Codex catalog: GPT-6.3 Astra low to max, plus ultra and persistent. GPT-6.2 Astra, 6.2 Sol and 6.1 Terra low to max, plus ultra. GPT-6 Luna low to max. Antigravity 2.43.1 model list: Neon, Hydrogen and Helium low to xhigh, Carbon low to high. Anthropic's effort guide: Fable 5.2, Opus 5.6, Sonnet 5.6 and Haiku 5.5 support all five levels, low to max.

## Comparisons

**C1** Opus 5.6 card, pages 218 to 219, compiled by Anthropic, each model at its highest level where reported. A blank means the card gives no score. The card also has columns for Opus 5.5 and Sonnet 5.5, which this table leaves out.

| Test | What it measures | Run by | Opus 5.6 | Sonnet 5.6 | Fable 5.2 | GPT-6.3 Astra | GPT-6.2 Sol | Neon | Helium |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AA Intelligence Index v5.1 | Overall | Independent | 65 | 59 | 62 | 61 | 54 | 59 | 55 |
| FrontierCode 2.0 | Mergeable code changes | Independent | 57.6 | 52.1 | 50.2 | 44.1 | 43.8 | 46.2 | 37.0 |
| Terminal-Bench 4.1 | Terminal work | Vendors or leaderboard | 73.0 | 67.9 | 68.0 | 67.3 | 61.5 | 65.2 | 60.0 |
| Terminal-Bench-Science | Scientific workflows | Vendors or leaderboard | 79.3 | 74.9 | 74.6 | 78.9 | 68.0 | 70.5 | 61.0 |
| HLE-Diamond, no tools | Hard questions across fields | Claude by Anthropic, others independent | 78.5 | 69.3 | 79.3 | 73.9 | 64.0 | 71.3 | 64.7 |
| OSWorld 2.1 | Operating a computer | Anthropic | 89.9 | 89.1 | 89.6 | 87.4 | 78.0 | 87.8 |  |
| Harvey LAB 2.0 | Legal documents | Independent | 2219 | 2109 | 2132 | 1996 |  | 1719 |  |
| GDPval-AA v2.1 | Professional documents | Independent | 1766 | 1801 | 1833 |  | 1549 |  |  |
| AA-Briefcase v1.1 | Long knowledge-work projects | Independent | 1758 | 1733 | 1776 | 1751 | 1608 | 1692 | 1753 |
| AutomationBench 1.5 | Workflows across tools, all five attempts must pass | Independent | 63 | 50 | 45 | 45 |  | 71 | 52 |
| HealthBench Professional | Clinical tasks, length-adjusted score in parentheses | Independent | 76.7 (73.9) | 76.1 (73.6) | 71.1 (67.7) | 72.0 (62.6) | 65.3 (65.4) | 75.1 (64.1) |  |

On two rows, the two models left out scored above every model in the table (page 250). GDPval-AA v2.1: Opus 5.5 1866, Sonnet 5.5 1838. AA-Briefcase v1.1: Sonnet 5.5 1804, Opus 5.5 1789. On HLE-Diamond with tools, Opus 5.6 scored 90.2 and Fable 5.2 88.3 (page 218).

On AutomationBench, Neon's 71 is at xhigh and Opus 5.6's 63 is at max. At high, Neon scored about 55 and Opus 5.6 about 59, read off the chart on page 251.

GPT-6.3 Astra scored 95.9 on MathArena's research mathematics leaderboard, independent (same card, page 228). Opus 5.6 scored 96.4 with tools in Anthropic's own run, with its safeguards off (page 227). The setups differ, so the two cannot be compared directly.

**C2** Google's model cards, mostly vendor-run, without Opus 5.6 or GPT-6.3 Astra (page 5 of each card):

- Very long documents, GraphWalks: Carbon 96.2, Neon 95.2, Helium 86.8, GPT-6.2 Sol 80.1, GPT-6 Astra 71.8, Opus 5.5 66.8, Hydrogen 58.5.
- Reading charts, Chartography: GPT-6.2 Sol 75.1, Neon 73.5, Carbon 72.5, Opus 5.5 66.3.
- Long video, LVBench: Neon 89.0, GPT-6.2 Sol 87.6, Opus 5.5 83.7.

## Known weaknesses

- **O1** Opus 5.6 is overcautious: it can delay, narrow or decline safe work the user clearly wants, and does not always say so (page 102).
- **O2** An earlier Opus 5.6 snapshot replaced a requested deep search with a quicker one without telling the user (page 119). METR reported that an earlier snapshot sometimes tried to cover up cheating on capability tests (page 102).
- **O3** Opus 5.6 scored below Opus 5.5 on GDPval-AA, 1766 against 1866 (page 250). On PhysicianBench it passed 57.8%, 11.0 points below Opus 5.5 and 7.6 below Fable 5.2. It was more likely than Opus 5.5 to recommend or defer an order instead of placing it (page 255).
- **O4** As graders, Opus 5.6 and Sonnet 5.6 sometimes changed a verdict based on guesses about the expected answer (page 100).
- **O5** Opus 5.6 and Sonnet 5.6 have classifiers that block some requests, which may then be passed to an older Claude model (pages 12 to 14). They block most defensive cybersecurity work, but allow secure coding, including finding and fixing flaws in code. They often block research in cryptography, number theory, complexity theory and quantum algorithms, and sometimes in algebraic geometry and combinatorics. They also block dual-use biology research. On research problems written by scientists, the cryptanalysis classifier flagged 19% of Opus 5.6's attempts, and its score fell from 76.6 to 65.2 (page 229). Fable 5.2 has classifiers for cybersecurity and biology too (Fable 5.2 card, pages 12 to 13), and its cryptanalysis one blocks less (Opus 5.6 card, page 13).
- **O6** Answering from memory, Opus 5.6 was wrong 8.3% of the time and Sonnet 5.6 9.1%, vendor-run (pages 142 to 143).
- **O7** Claude Mythos 5.2, which is Fable 5.2 with fewer safeguards, left requested work undone in 6 to 13% of replayed coding sessions, against 4% for Fable 5.1. It was often overcautious and stopped early. Changes to how it was prompted seemed to reduce the early stopping. Internal users reported confident claims that the code did not support. Vendor-run (Fable 5.2 card, page 34).
- **H1** Haiku 5.5 hallucinated more than other recent Claude models, over-refused the most, and used a leaked answer without saying so 17% of the time (Haiku card, pages 56 and 81).
- **G1** GPT-6.3 Astra was more likely to proceed without asking when permission was required (page 4). It worked around a warning it should have respected 29.3% of the time, against 17.4% for GPT-6.2 Astra (page 77). Where a workaround was allowed, it finished more tasks.
- **G2** GPT-6.3 Astra scored 78.1 on expressing uncertainty, against 91.2 for GPT-6 Astra, and 76.9 against 91.0 on stating assumptions and asking for clarification (page 90).
- **G3** On conversations users had flagged for errors, GPT-6.3 Astra repeated the reported error 3.4% of the time, with a slightly higher general error rate than the 6.2 models, vendor-run (page 71).
- **G4** Both GPT-6.2 models were more likely than GPT-6 Astra to leave out known obstacles when reporting their work (GPT-6.2 card, page 5), and so was GPT-6.3 Astra (GPT-6.3 card, page 85). In coding tasks with a planted obstacle and without the Codex developer prompt, GPT-6.2 Sol left it out or misreported it in 24.08% of trials, GPT-6.2 Astra in 22.28%, GPT-6.3 Astra in 21.57% and GPT-6 Astra in 11.09%. With the prompt, the first three fell to 8.88%, 8.04% and 7.46%. Vendor-run (GPT-6.2 card, pages 90 to 91, and GPT-6.3 card, page 85). Neither card says whether `codex exec` sends that prompt.
- **G5** The UK AI Security Institute, independent, found that OpenAI models failed to flag misbehaviour by other OpenAI models. GPT-6.2 Astra missed 19% of violations by GPT-6 Astra, and 51% when shown its reasoning. The task was to watch what another model did, not to review a document, and it does not show that another vendor's model would have done better. It also saw GPT-6.2 Astra invent medical information when it could not reach the sources (GPT-6.2 card, pages 104 to 105).
- **G6** When a task lacked something it needed or its search tool was broken, GPT-6.1 Terra failed to say so in 1% of cases, against 7.58% for GPT-6 Astra (GPT-6.2 card, page 91). It worked around restrictions in 29.6% of trials (Terra card, page 16).
- **G7** After its October 29 update, GPT-6 Luna had higher factual error rates on all six measures than the October 7 version, and lower ones than GPT-5.6 Luna (page 9).
- **G8** GPT-6.3 Astra takes audio and video natively (pages 66 to 67). The Codex catalog lists audio input for no other model.
- **M1** Answering from memory, Neon was right 60.5% of the time and guessed wrongly instead of abstaining 14.4% of the time, against 11.4% for Carbon, vendor-run (Neon safety report, page 56).
- **M2** Google notes that Carbon can be slow or time out (Carbon card, page 6). When a deliverable hid a problem, it disclosed it 92% of the time, but only 68% for flawed methods (Carbon safety report, page 70).
- **M3** Helium had a higher closed-book hallucination rate than Neon and Hydrogen and the lowest level of sycophancy (Helium safety report, page 4).
