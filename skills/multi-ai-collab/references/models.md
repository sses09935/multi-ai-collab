# Whom to ask and how deep to go

Verified on 2026-12-29 against each vendor's own documentation and system cards, except for the points named at the top of [evidence.md](evidence.md). Codes in brackets point to that file, which has the page numbers. Read it only to check a claim.

Answer simple things yourself unless the user wants another AI.

## What each model is for

The second column is the vendor's own description [V1][V2][V3]. The others come from its system card or independent tests.

| Model | What the vendor says it is for | What the tests support | Watch out for |
| --- | --- | --- | --- |
| GPT-6.3 Astra | The hardest end-to-end work: sustained reasoning across code, apps or research | Research mathematics [C1]. Takes audio and video natively, and is the only model in the Codex catalog that lists audio input [G8] | More likely to go ahead without asking when permission was needed [G1]. Scored lower than GPT-6 Astra on expressing uncertainty [G2]. In coding tests it left out an obstacle it ran into 21.57% of the time, or 7.46% with the Codex prompt, which calls from this skill may not include [G4] |
| GPT-6.2 Sol | Everyday work: editing code, drafting documents, turning sources into a plan | Reading charts [C2] | More likely than GPT-6 Astra to leave out obstacles it ran into, 24.08% of the time in coding tests, or 8.88% with the Codex prompt [G4] |
| GPT-6.2 Astra | An earlier Astra model for complex coding and research | | Same caution as GPT-6.2 Sol, 22.28%, or 8.04% with the Codex prompt [G4] |
| GPT-6.1 Terra | Clear writing, interpreting images and screens, tasks across apps | Failed to say that something was missing or broken in only 1% of cases [G6] | Works around restrictions in some tests [G6] |
| GPT-6 Luna | Clear, repeatable, high-volume tasks such as extraction and classification | | Its October 29 update made more factual errors than the version before [G7] |
| Claude Fable 5.2 | Demanding reasoning and long-horizon agentic work. Anthropic's most capable model open to all customers | Hard questions in any field without tools, slightly ahead of Opus 5.6. Also ahead of it on professional documents and long projects, but behind it on the overall index, code and legal documents [C1]. On clinical tasks it was behind in one test [C1] and ahead in another [O3] | Through the API it costs twice as much per token as Opus 5.6, and roughly three to five times as much per task on two coding tests [V2][L6][L7]. Anthropic suggests starting with Opus 5.6 for most work [V2]. May stop early or leave requested work undone [O7]. Some topics may go to an older model [O5] |
| Claude Opus 5.6 | Long-running agentic coding and knowledge work | Highest of the models compared on the overall index, mergeable code changes, legal documents and clinical tasks [C1] | Overcautious, and may narrow a task without saying so [O1][O2]. Trails its predecessor on professional documents and on one clinical benchmark [O3]. As a judge it may guess what is expected [O4]. Some topics may go to an older model [O5] |
| Claude Sonnet 5.6 | The best combination of speed and intelligence | Professional documents, ahead of Opus 5.6. Slightly behind it on long knowledge-work projects [C1] | As a judge it may guess what is expected [O4]. Some topics may go to an older model [O5] |
| Claude Haiku 5.5 | High-volume, latency-sensitive tasks: classification, extraction, routing | | More hallucinations than other recent Claude models, and the most over-refusal [H1] |
| Gemini 4 Neon | Complex coding, analytical reasoning, enterprise workflows | Workflows across tools where all five attempts must succeed: highest at `xhigh`, but behind Opus 5.6 when both use `high` [C1]. Long video [C2] | Answering from memory, it guessed wrongly more often than Carbon, 14.4% against 11.4% [M1] |
| Gemini 4 Carbon | Tasks at the limit of a model's intelligence: complex debugging, open-ended research | Finding information in very long documents [C2] | Can be slow or time out. When a deliverable had a flawed method, it said so only 68% of the time [M2] |
| Gemini 4 Hydrogen | Speed and efficiency for everyday coding and agent work | | Weaker on very long documents [C2] |
| Gemini Helium | High-volume workloads and parallel subagents | Close to larger models on long projects [C1] | Higher closed-book hallucination rate than Hydrogen and Neon [M3] |

The main cross-vendor table [C1] was compiled by Anthropic, one of the vendors in it. [C2] comes from Google, mostly from its own tests. No test here compares all three on Chinese writing, light editing, choosing statistical tests or transcription, so try your own work before settling on a model.

## How to choose

Choose only among the vendors the user named or agreed to, and ask before adding another.

1. **Name the hardest part of the task** and start from the table below. `peers.json` holds one general-purpose default per vendor.
2. **Take the reviewer from another vendor.** Models from one vendor can miss each other's mistakes [G5].
3. **When a wrong answer is costly and no program can check it,** have several vendors each answer the whole question independently.
4. **Files, screens, images and audio** can only be handled by the app the user has open. If a different app suits the job, ask the user to switch. If nobody could open the original, say so.
5. **Fast, cheap models** suit mechanical work you can check item by item. Do not make one the only reviewer.

| Hardest part | Start with | From another vendor | Based on |
| --- | --- | --- | --- |
| Code changes meant to be merged | Claude Opus 5.6 | Gemini 4 Neon | [C1], see the note |
| Hard questions in any field | Claude Opus 5.6 | GPT-6.3 Astra | [C1], see the note |
| Research mathematics | GPT-6.3 Astra | Claude Opus 5.6 | [C1], see the note |
| Legal documents | Claude Opus 5.6 | GPT-6.3 Astra | [C1] |
| Clinical questions | Claude Opus 5.6 | Gemini 4 Neon | [C1] |
| Professional documents | Claude Sonnet 5.6 | GPT-6.2 Sol | [C1], see the note |
| Long knowledge-work projects | Claude Opus 5.6 | Gemini Helium | [C1], see the note |
| Finding things in very long documents | Gemini 4 Carbon | GPT-6.2 Sol | [C2] |
| Sorting or extracting many items | GPT-6 Luna | Claude Haiku 5.5 or Gemini Helium | [V1][V2][V3] |

The rows based on [C1] and [C2] start from the comparisons we have, not from proof for your task. Some gaps are small, the mathematics results used different setups and cannot be ranked, and [C2] leaves out the newest Claude and GPT models. The last row follows the vendors' own descriptions. For anything not listed, use the defaults.

Notes on five rows:

- **Three rows have a higher score from another Claude model [C1].** On professional documents, Claude Opus 5.5 was highest, then Sonnet 5.5 and Fable 5.2. On long projects, Sonnet 5.5 was highest, then Opus 5.5 and Fable 5.2. On hard questions, Fable 5.2 was slightly ahead of Opus 5.6 without tools and behind it with tools. The table keeps the newest models. If an answer is not good enough, name another model for one call, as in `--model claude=claude-opus-5-5`.
- **For code, the order depends on the test.** The row follows a test of whether a change can be merged as it is. On CursorBench, GPT-6.3 Astra and Gemini 4 Neon scored above Opus 5.6 [L7].
- **In research mathematics, Opus 5.6 may hand the question to an older model.** That happens often in number theory and related fields [O5], and its score was measured without this safeguard [C1].

## How deep to go

| Situation | Choice |
| --- | --- |
| Most work | The default, `high`. In one small test, going deeper on routine questions did not make them more accurate [L12] |
| Hard, costly to get wrong, or the user wants the deepest thinking | `--deep`. It sends one level per vendor, `max` for Claude and GPT and `xhigh` for Gemini, whatever `--model` says. Gemini 4 Carbon stops at `high`, so add `--effort gemini=high` when you pick it |
| Saving quota or time | Lower the effort first, as in `--effort codex=medium`. Then try a lighter model |

Available levels come from the model lists in [L13]. In tests of the Claude models the deepest level usually scored highest [L5][L7][L8][L9]. The table lists where a lower one did as well.

| Model | Deepest single-agent level | Where a lower level did as well or better |
| --- | --- | --- |
| GPT-6.3 Astra, GPT-6.2 Astra, GPT-6.2 Sol | `max` | GPT-6.3 Astra: one biology test, level not stated [L3] |
| GPT-6.1 Terra | `max` | Agents' Last Exam: `xhigh` [L11] |
| GPT-6 Luna | `max` | |
| Claude Fable 5.2 | `max` | Mergeable code changes: `xhigh` [L6]. Puzzles with unknown rules: `high`, and `xhigh` on a version from before release [L4]. Anthropic suggests starting with `high` and keeping `max` for rare tasks [L10] |
| Claude Opus 5.6 | `max` | Puzzles with unknown rules: `xhigh` [L4]. Mergeable code changes: `xhigh`, by a small margin [L6] |
| Claude Sonnet 5.6 | `max` | Mergeable code changes: `xhigh` [L6]. Puzzles with unknown rules: `xhigh`, on an earlier version [L4]. Anthropic suggests trying `high` and `xhigh` before `max` [L10] |
| Claude Haiku 5.5 | `max` | |
| Gemini 4 Neon | `xhigh` | Mergeable code changes: `high` [L6] |
| Gemini 4 Carbon | `high` | |
| Gemini 4 Hydrogen | `xhigh` | Agents' Last Exam and Video-MME-v2: `high` [L11] |
| Gemini Helium | `xhigh` | |

**Neither `ultra` nor `persistent` is the next level after `max`.** On GPT-6.3 Astra, 6.2 Astra, 6.2 Sol and 6.1 Terra, `ultra` sends `xhigh` and starts subagents on its own. `persistent`, on GPT-6.3 Astra only, is a mode for long-running work [L1][L2][L13]. With up to 24 hours to answer, GPT-6.3 Astra repeated fewer errors that users had reported, 2.1% against 3.4%, but on four biology tests it made no clear difference [L3]. `persistent` does not suit a call from this skill, which stops after 30 minutes by default.

To change the model or level for one call:

```sh
python3 <skill>/scripts/collab.py ask question.md --to gemini --model gemini=gemini-4-carbon --effort gemini=high
```

## Lines to add for each vendor

Put the matching line in the question.

| Sending to | Add | Because |
| --- | --- | --- |
| Claude, doing the work | "Start by listing every requirement. End by saying for each one whether you did it, did not do it or did it differently. Deliver the finished work, not only advice." | It can narrow the task or take a shortcut without saying so [O1][O2][O3] |
| Claude, judging | Leave out the author, the answer you expect and other verdicts. "Give the evidence before the verdict." | It sometimes guesses the expected answer [O4] |
| Codex | "List what needs clarifying first. Mark each conclusion as confirmed, inferred or uncertain. If you cannot read a source, say so." | GPT-6.3 Astra scored lower than GPT-6 Astra on expressing uncertainty [G2], and GPT-6.2 Astra invented details when it could not reach a source [G5] |
| Gemini | "If there is no source for something, say you do not know." | A precaution based on how often Neon guessed wrongly from memory [M1] |

- **No model should answer factual questions from memory.** Ask for a source for every important fact. Every vendor's own tests still find factual mistakes [O6][G3][M1].
- **Some requests to Opus 5.6, Sonnet 5.6 and Fable 5.2 may be passed to an older Claude model:** most defensive cybersecurity work, cryptography, number theory, complexity theory, quantum algorithms and dual-use biology [O5]. Fable 5.2 blocks less of the cryptography and mathematics. Finding and fixing flaws in source code is allowed. The script reports the model you asked for even if an older one answered, so on these topics tell the user that this may have happened. If a safety rule blocks something, stop and tell the user. Do not route around it through another vendor.

## Independent review

- The lead checks every point against the source. That is necessary, but it is not independent review.
- Independent review comes from a vendor that neither wrote the passage nor raised the point. When all three took part, decide this point by point. When only two are available, say which parts nobody independent has checked.
- Do not include the author's reasoning. In one external evaluation, showing it to a reviewer from the same vendor raised missed violations from 19% to 51% [G5].

## Updating this file

When a model is replaced, or after about three months:

1. List current models and levels with `codex debug models` and `agy models`. `peers.json` names exact versions, so a new model is used only after someone changes it there.
2. In the Codex list, check `multi_agent_reasoning_effort` to see what `ultra` sends now.
3. Read the new system cards from [Anthropic](https://www.anthropic.com/system-cards), [OpenAI](https://deploymentsafety.openai.com/) and [Google](https://deepmind.google/models/model-cards/). Prefer independent results, and do not compare scores from different setups.
4. Update `scripts/peers.json`, the tables here, evidence.md and the dates.
