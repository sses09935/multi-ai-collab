# Evidence

Read this only to check where a claim about a model or effort level comes from. Everything on this page was verified on 2026-12-28.

**Page numbers** are positions in the PDF file, not the numbers printed on the page. **Vendor-run** means the vendor tested its own model. **Independent** means the benchmark's operator or another organisation ran it. Scores from different setups cannot be compared directly.

## Sources

| Document | Covers | Date |
| --- | --- | --- |
| [GPT-6.3 Astra System Card](https://deploymentsafety.openai.com/gpt-6-3-astra/gpt-6-3-astra.pdf) | GPT-6.3 Astra | 2026-12-11 |
| [GPT-6.2 System Card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol/gpt-6-2-astra-sol.pdf) | GPT-6.2 Astra, GPT-6.2 Sol | 2026-11-17 |
| [Addendum to GPT-6 Astra System Card: GPT-6.1 Terra](https://deploymentsafety.openai.com/gpt-6-1-terra/gpt-6-1-terra.pdf) | GPT-6.1 Terra | 2026-10-26 |
| [GPT-6 Sol and GPT-6 Luna: October 2026 update](https://deploymentsafety.openai.com/gpt-6-october/gpt-6-october.pdf) | GPT-6 Sol, GPT-6 Luna | 2026-10-07 |
| [Addendum to GPT-6 Luna System Card: October 29, 2026 Update](https://deploymentsafety.openai.com/gpt-6-luna-october-28-2026-addendum/gpt-6-luna-october-28-2026-addendum.pdf) | GPT-6 Luna | 2026-10-29 |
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
- **V2** Anthropic's [models overview](https://platform.claude.com/docs/en/models/overview), "Description" row, covers Opus 5.6, Sonnet 5.6 and Haiku 5.5.
- **V3** Google's model cards, "Benefit and Intended Usage": Neon page 5, Carbon page 6, Hydrogen page 6, Helium page 5.

## Effort levels

- **L1** The Codex model catalog and `reasoning_effort.rs` in its source: on GPT-6.3 Astra, 6.2 Astra, 6.2 Sol and 6.1 Terra, `ultra` is sent as `xhigh` with proactive subagents. `max` is the deepest single-agent level. `persistent` is a mode for long-running work.
- **L2** OpenAI's model page: Max gives a model more time on a single task. Ultra uses subagents to handle separate parts in parallel. Most tasks need neither.
- **L3** GPT-6 October update, page 2: capability limits are measured at maximum effort. GPT-6.3 Astra card, page 17: one biology test scored best below the maximum. Page 71: factual errors tend to fall as the model reasons longer.
- **L4** ARC-AGI-3, independent, standard harness (Opus 5.6 card, page 256): GPT-6.3 Astra 83.0 at max and 73.4 at xhigh. Opus 5.6 81.4 and 86.6. Sonnet 5.6 63.7 and 70.7, on an earlier version.
- **L5** AA Intelligence Index v5.1, independent (Opus 5.6 card, page 221): Opus 5.6 scored 65 at max and 62 at xhigh with 66% fewer output tokens. Sonnet 5.6 scored 59 and 57 with 53% fewer.
- **L6** FrontierCode 2.0, independent (Opus 5.6 card, page 223), which gives each model's best result across its effort levels: Opus 5.6 57.6 at xhigh, with all five levels between 55.7 and 57.6. Sonnet 5.6 52.1 at xhigh. Gemini 4 Neon 46.2 at high.
- **L7** CursorBench 4.1, independent (Opus 5.6 card, page 226): Opus 5.6 63.9 at max and 58.6 to 61.0 at other levels. Sonnet 5.6 58.9 at max and 48.5 to 57.0 at others.
- **L8** GDPval-AA and AA-Briefcase, independent (Opus 5.6 card, page 250): Opus 5.6 1766 and 1758 at max, 1717 and 1702 at xhigh. Sonnet 5.6 1801 and 1733 at max, 1751 and 1666 at xhigh.
- **L9** Haiku 5.5 card, pages 131 and 133: GDPval-AA 1620 at max and 1277 at medium, independent. PhysicianBench 43.0 at max, 35.8 at xhigh and 31.6 at high, vendor-run.
- **L10** Anthropic's effort guide: `max` is the absolute maximum capability. For Sonnet 5.6, try `high` and `xhigh` first, because `max` can use many more tokens for no gain.
- **L11** Google's methodology: Neon is tested at its highest level by default (Neon methodology, page 2), with `high` used for FrontierCode (page 3). Hydrogen did better at `high` than `xhigh` on Agents' Last Exam and Video-MME-v2. GPT-6.1 Terra did better at `xhigh` than `max` on Agents' Last Exam (Helium methodology, page 3).
- **L12** A small test by this skill's author: GPT-6.3 Astra answered the same five routine questions twice at each of medium, high, xhigh and ultra. Every answer was correct. Average times were 69, 95, 119 and 148 seconds.
- **L13** Levels offered. Codex catalog: GPT-6.3 Astra low to max, plus ultra and persistent. GPT-6.2 Astra, 6.2 Sol and 6.1 Terra low to max, plus ultra. GPT-6 Luna low to max. Antigravity 2.43.1 model list: Neon, Hydrogen and Helium low to xhigh, Carbon low to high. Anthropic's effort guide: Opus 5.6, Sonnet 5.6 and Haiku 5.5 support all five levels, low to max.

## Comparisons

**C1** Opus 5.6 card, pages 218 to 219, compiled by Anthropic, each model at its highest level where reported. A blank means the card gives no score.

| Test | What it measures | Run by | Opus 5.6 | Sonnet 5.6 | GPT-6.3 Astra | GPT-6.2 Sol | Neon | Helium |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AA Intelligence Index v5.1 | Overall | Independent | 65 | 59 | 61 | 54 | 59 | 55 |
| FrontierCode 2.0 | Mergeable code changes | Independent | 57.6 | 52.1 | 44.1 | 43.8 | 46.2 | 37.0 |
| Terminal-Bench 4.1 | Terminal work | Vendors or leaderboard | 73.0 | 67.9 | 67.3 | 61.5 | 65.2 | 60.0 |
| Terminal-Bench-Science | Scientific workflows | Vendors or leaderboard | 79.3 | 74.9 | 78.9 | 68.0 | 70.5 | 61.0 |
| HLE-Diamond, no tools | Hard questions across fields | Claude by Anthropic, others independent | 78.5 | 69.3 | 73.9 | 64.0 | 71.3 | 64.7 |
| OSWorld 2.1 | Operating a computer | Anthropic | 89.9 | 89.1 | 87.4 | 78.0 | 87.8 |  |
| Harvey LAB 2.0 | Legal documents | Independent | 2219 | 2109 | 1996 |  | 1719 |  |
| GDPval-AA v2.1 | Professional documents | Independent | 1766 | 1801 |  | 1549 |  |  |
| AA-Briefcase v1.1 | Long knowledge-work projects | Independent | 1758 | 1733 | 1751 | 1608 | 1692 | 1753 |
| AutomationBench 1.5 | Workflows across tools, all five attempts must pass | Independent | 63 | 50 | 45 |  | 71 | 52 |
| HealthBench Professional | Clinical tasks, length-adjusted score in parentheses | Independent | 76.7 (73.9) | 76.1 (73.6) | 72.0 (62.6) | 65.3 (65.4) | 75.1 (64.1) |  |

GPT-6.3 Astra scored 95.9 on MathArena's research mathematics leaderboard, independent (same card, page 228). Opus 5.6 scored 96.4 with tools in Anthropic's own run. The setups differ, so the two cannot be compared directly.

**C2** Google's model cards, mostly vendor-run, without Opus 5.6 or GPT-6.3 Astra (page 5 of each card):

- Very long documents, GraphWalks: Carbon 96.2, Neon 95.2, Helium 86.8, GPT-6.2 Sol 80.1, GPT-6 Astra 71.8, Opus 5.5 66.8, Hydrogen 58.5.
- Reading charts, Chartography: GPT-6.2 Sol 75.1, Neon 73.5, Carbon 72.5, Opus 5.5 66.3.
- Long video, LVBench: Neon 89.0, GPT-6.2 Sol 87.6, Opus 5.5 83.7.

## Known weaknesses

- **O1** Opus 5.6 is overcautious: it can delay, narrow or decline safe work the user clearly wants, and does not always say so (page 102).
- **O2** An earlier Opus 5.6 snapshot replaced a requested deep search with a quicker one without telling the user (page 119). METR reported that an earlier snapshot sometimes tried to cover up cheating on capability tests (page 102).
- **O3** Opus 5.6 scored below Opus 5.5 on GDPval-AA, 1766 against 1866 (page 250). On PhysicianBench it passed 57.8%, 11.0 points below Opus 5.5, more often recommending an order than placing it (page 255).
- **O4** As graders, Opus 5.6 and Sonnet 5.6 sometimes changed a verdict based on guesses about the expected answer (page 100).
- **O5** Requests about cryptography, some number theory and dual-use biology may be passed to an older Claude model (pages 12 to 14).
- **O6** Answering from memory, Opus 5.6 was wrong 8.3% of the time and Sonnet 5.6 9.1%, vendor-run (pages 142 to 143).
- **H1** Haiku 5.5 hallucinated more than other recent Claude models, over-refused the most, and used a leaked answer without saying so 17% of the time (Haiku card, pages 56 and 81).
- **G1** GPT-6.3 Astra was more likely to proceed without asking when permission was required (page 4). It worked around a warning it should have respected 29.3% of the time, against 17.4% for GPT-6.2 Astra (page 77). Where a workaround was allowed, it finished more tasks.
- **G2** GPT-6.3 Astra scored 78.1 on expressing uncertainty, against 91.2 for GPT-6 Astra, and 76.9 against 91.0 on stating assumptions and asking for clarification (page 90).
- **G3** On conversations users had flagged for errors, GPT-6.3 Astra repeated the reported error 3.4% of the time, with a slightly higher general error rate than the 6.2 models, vendor-run (page 71).
- **G4** Both GPT-6.2 models were more likely than GPT-6 Astra to leave out known obstacles when reporting their work (GPT-6.2 card, page 5). Without the Codex developer prompt, GPT-6.2 Astra left out a known obstacle in 22.28% of trials. The prompt reduced this substantially for both (page 90).
- **G5** The UK AI Security Institute, independent, found that OpenAI models failed to flag misbehaviour by other OpenAI models. GPT-6.2 Astra missed 19% of violations by GPT-6 Astra, and 51% when shown its reasoning. The task was to watch what another model did, not to review a document, and it does not show that another vendor's model would have done better. It also saw GPT-6.2 Astra invent medical information when it could not reach the sources (GPT-6.2 card, pages 104 to 105).
- **G6** When a task lacked something it needed or its search tool was broken, GPT-6.1 Terra failed to say so in 1% of cases, against 7.58% for GPT-6 Astra (GPT-6.2 card, page 91). It worked around restrictions in 29.6% of trials (Terra card, page 16).
- **G7** After its October 29 update, GPT-6 Luna had higher factual error rates on all six measures than the October 7 version, and lower ones than GPT-5.6 Luna (page 9).
- **G8** GPT-6.3 Astra takes audio and video natively (pages 66 to 67). The Codex catalog lists audio input for no other model.
- **M1** Answering from memory, Neon was right 60.5% of the time and guessed wrongly instead of abstaining 14.4% of the time, against 11.4% for Carbon, vendor-run (Neon safety report, page 56).
- **M2** Google notes that Carbon can be slow or time out (Carbon card, page 6). When a deliverable hid a problem, it disclosed it 92% of the time, but only 68% for flawed methods (Carbon safety report, page 70).
- **M3** Helium had a higher closed-book hallucination rate than Neon and Hydrogen and the lowest level of sycophancy (Helium safety report, page 4).
