# multi-ai-collab

**English** · [繁體中文](README.zh-TW.md)

A skill that lets the AI you are already using bring in the others, then has them check each other. Tested with Claude Code, Codex and the Antigravity CLI (Gemini).

Many collaboration tools are built for engineers reviewing code. This one also fits reports, research, checking numbers and documents written for other people.

## Just talk normally

| You say | What it does |
| --- | --- |
| "Have GPT work this out too" | Sends the numbers and definitions it needs, and finds the step where the two answers split |
| "Get all three AIs on this report until it holds up" | Sets the standard, splits the work, merges it, then has fresh sessions of all three review it and fixes what they find |
| "Ask the other AIs if the new version is really better" | Hides the version names, shows the two as A and B in alternating order, and asks each AI to pick one and say why |
| "What does Gemini think?" | Asks one question, checks the answer first, then tells you what it used |

## What you get back

> **You:** Is notice-new.md really better than notice-old.md? Ask the other AIs, I want an unbiased answer.
>
> **Claude:** No, the new notice isn't better as it stands. Codex (GPT), Gemini and a fresh Claude session each picked the old one, without being told which version was newer.
>
> 1. **The date is wrong.** It says "Saturday 15 November 2026", but the 15th is a Sunday.
> 2. **The wheelchair directions are gone.** A wheelchair user could get stuck at the entrance.
>
> Use the old one for now. The new layout would be the better notice once the date is fixed and the wheelchair line is back. I didn't change either notice.

Shortened from a real run on 2026-12-28. Both errors had been planted.

The skill is written in English and tells the AI to answer in your language. A [Traditional Chinese copy](docs/zh-TW/SKILL.md) is included for reading.

## Install

You need Python 3.9 or later and at least two of these command line tools, installed and signed in:

| AI | Tool | Account |
| --- | --- | --- |
| Claude | Claude Code | Claude Pro or higher, or a Console account |
| GPT | Codex | ChatGPT Plus or higher, or an API key |
| Gemini | Antigravity CLI | Google AI Pro or higher for the default model, or a free account if you ask your AI to switch the Gemini model to `gemini-helium` |

Using Claude, ChatGPT or Gemini in the browser is not enough. [Install and sign in](skills/multi-ai-collab/references/troubleshooting.md#the-three-command-line-tools) has the commands. If you are not sure what your computer already has, the message below lets your AI find out and help.

Paste this to the AI you are using:

```text
Install this skill: https://github.com/sses09935/multi-ai-collab
Then run its check command to see which AIs are available. Two are enough.
If Python 3.9+ or a tool I need is missing, ask me before installing it
and walk me through signing in.
```

With Node.js 22.20 or later, `npx skills add https://github.com/sses09935/multi-ai-collab -g` also works.

To install it yourself, copy the whole `skills/multi-ai-collab` folder to these two places:

| For | Location |
| --- | --- |
| Claude Code | `~/.claude/skills/multi-ai-collab` |
| Codex, Antigravity | `~/.agents/skills/multi-ai-collab` |

Whichever way you installed it, start a new conversation and say "show me which AIs can work together".

## Uninstall

Tell your AI: "Remove multi-ai-collab from this computer, however it was installed, and keep my .collab/ records." To do it yourself, delete the folder from the two places above. If you installed it with `npx`, run `npx skills remove multi-ai-collab -g`. Records stay in the `.collab/` folders, and in the Antigravity CLI's own history, until you [delete them](skills/multi-ai-collab/references/troubleshooting.md#records).

## How it works

1. **The AI you are talking to leads.** Only it can edit files. The others receive text and return text. The script switches off or locks down their tools and runs them in an empty temporary folder.
2. **Everyone thinks independently first.** Every call is a new session. In the first round nobody is shown another AI's answer. Reviewers later receive the work they are asked to check.
3. **Work goes to the model that suits it.** Strengths and weaknesses come from the vendors' own documentation and system cards. [The evidence](skills/multi-ai-collab/references/evidence.md) is listed with its limits, and with page numbers where there are any.
4. **Facts are not put to a vote.** Disagreements go back to the source. A point raised by only one AI can still be right.
5. **Reviews have up to four passes.** Is a piece missing, is it correct, can a reader use it, and is it better than the last version. If you only want an opinion on a finished piece, it runs one.

## What is different

- **You choose how deep to go.** The everyday setting is `high`. For hard work, say "use the deepest setting". Codex's `ultra` does not count: its model catalog and source show that `ultra` on GPT-6.3 Astra sends `xhigh` and spawns subagents, while the deepest single-agent level is `max`. That is also the deepest for Claude. For Gemini it is `xhigh`, or `high` on Gemini 4 Carbon ([all levels](skills/multi-ai-collab/references/models.md#how-deep-to-go)).
- **A different vendor does the checking.** The UK AI Security Institute found that GPT-6.2 Astra missed 19% of the violations by another OpenAI model, and 51% when shown its reasoning ([evidence G5](skills/multi-ai-collab/references/evidence.md#known-weaknesses)). As a precaution, at least one reviewer here comes from another vendor. If none is available, you are told which parts nobody independent has checked.
- **A new version has to win.** If it does not beat the old one, it does not replace it.

If you want another agent to edit your code directly, [agent-cast](https://github.com/KKKKhazix/khazix-skills/tree/main/agent-cast) and [codex-plugin-cc](https://github.com/openai/codex-plugin-cc) are better choices.

## Data and cost

- **It sends only when you ask for another AI.** Name one and only that one gets the text. "Another AI" means one of them. "The other AIs" means all you have installed, and a review then adds a fresh session of the AI you are talking to. If you do not mention another AI, it says who would receive the text and asks first. If the one you named cannot be reached, it asks before trying a different one.
- Text you send is processed in that vendor's cloud: Anthropic for Claude, OpenAI for GPT, Google for Gemini. The script blocks text that looks like a password or key, but it cannot catch everything private, so do not send what should stay with you. You can ask your AI to show you the text before it goes out. What a tool adds by itself is not part of that.
- **To keep everything away from one vendor,** do not install its tool. If it is already installed, tell your AI, for Google: "Delete the gemini entry from scripts/peers.json in every copy of multi-ai-collab, then run check to confirm it is gone." The other entries are `codex` for OpenAI and `claude` for Anthropic. This skill then has no way to send anything there. If the AI you are talking to comes from that vendor, your own conversation with it still goes there. Updating the skill brings the entry back, so do it again after an update.
- Whether a vendor may also use that text to improve its products depends on your settings there. Antigravity's [terms](https://antigravity.google/terms) allow it, with people reviewing some of it, unless you change that setting.
- Every question uses quota on that vendor's plan. Short questions take from a few seconds to a couple of minutes. Long documents and the deepest level can take several minutes.
- Each command line tool may also send some context of its own, such as the email address you signed in with, or your global rules, the standing instructions you saved for that tool. See [what reviewers can see](skills/multi-ai-collab/references/review.md#what-reviewers-can-see).
- The skill keeps its records on your computer, in a `.collab/` folder inside the folder you are working in. The Antigravity CLI also keeps its own copy of every question and answer on your computer, and has no setting to stop it. You can [delete both](skills/multi-ai-collab/references/troubleshooting.md#records) whenever you like.
- It only calls the three official command line tools and never touches sign-in credentials. Antigravity's terms explicitly permit calling it from another tool and using headless mode.

## Limits

- Reviewers cannot see images, layout, audio or interaction. Check those yourself.
- Even if all three AIs approve, the result can still be wrong. Check important numbers against the original.
- Models change. The tables were last verified on 2026-12-28, and [models.md](skills/multi-ai-collab/references/models.md#updating-this-file) explains how to update them.
- Real calls have only been tested on macOS, not on Linux or Windows.

## If something goes wrong

Ask your AI "is the answer back yet?" It looks up the status before sending anything again, to avoid using quota twice. [Common problems and fixes](skills/multi-ai-collab/references/troubleshooting.md#when-something-goes-wrong) covers sign-in, network and model errors.

## What has been tested

Run on one Mac on 2026-12-28, in small numbers, so treat these as a guide.

| Test | Result |
| --- | --- |
| Do everyday requests select this skill | Claude Opus 5.6: 11 of 11, and 6 of 6 after the skill was rewritten in English. GPT-6.3 Astra: 17 of 18, where it also opened the skill for "which codes better, Claude or GPT", and 6 of 6 after the rewrite. Gemini 4 Neon: 18 of 18, but it only chose from descriptions. The sentence suggested after installing worked in all three tools, in English and Chinese |
| A second opinion, start to finish | A ratio with a planted error, 31 days counted as 30. It took 29 seconds with Claude leading, on an earlier draft, and 102 seconds with Antigravity leading. Both traced the difference to the day count and did not reveal the user's answer to the other AI. With Codex leading, a second question was also correct. Codex and Antigravity had to run the script outside their sandbox |
| Working together until nothing is wrong | A one-page report from two data files, three times with Claude leading and twice with Codex. It took about 5 to 14 minutes, and every number in the reports was correct. All three AIs took part in the latest run, and each of them passed the final text. Gemini was not installed for the others, and every answer said so |
| Comparing two versions, and review only | Three comparisons and two reviews, about 1 to 6 minutes each. Every run found the planted errors and left the files alone |
| Long text and `--deep` | Claude and Codex read 282,132 bytes to the end. The Antigravity CLI dropped everything after 192,000 bytes without a warning, so the script now stops at 190,000, which Gemini read to the end. All three accepted their deepest level |
| Peers have no tools | Pushed to use every tool they had, Claude Code 2.1, Codex 0.180 and the Antigravity CLI 1.6.4 and 1.5.27 could not read a file, view an image, search the web, start a subagent or get data from an installed plugin |
| Install and uninstall | `npx skills add` and `remove`, from a local copy, put the files in the two places above and took them away again |
| Script | 40 offline tests pass on macOS and Linux, from Python 3.9 to 3.15. Killed in the middle of real calls, it left none of the three peers running |
| Not tested | Real calls on Linux or Windows |

## Tests

```sh
python3 -m unittest discover tests
```

They run offline with fake command line tools and use no quota. The trigger questions are in [tests/triggers.json](tests/triggers.json).

## Contributors

| Who | What they did |
| --- | --- |
| [Claude](https://github.com/claude) | Wrote the text and code and ran the tests. New sessions of it also reviewed every round |
| [Codex](https://github.com/codex) | Reviewed the text and code in every round and raised most of the problems |
| [Antigravity](https://github.com/google-antigravity) | Reviewed the text and code in every round and led some of the test runs |

[@sses09935](https://github.com/sses09935) set the goals and made the decisions. All three AIs are co-authors of every commit. GitHub's own Contributors page lists only those with a GitHub account, and Antigravity does not have one.

## Credits and license

[docs/CREDITS.md](docs/CREDITS.md) lists the repositories that shaped the design and what was learned from each. The text and code here are original.

Licensed under [Apache-2.0](LICENSE).
