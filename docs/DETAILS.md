# Details

[Back to the README](../README.md) · **English** · [繁體中文](zh-TW/DETAILS.md)

You don't need this page to use the skill. It holds what the README leaves out.

It suits reports, research, checking numbers and documents written for other people, as well as code. The skill itself is written in English and tells the AI to answer in your language.

## How it works

1. **The AI you are talking to leads.** Only it can edit files. The others receive text and return text. The script switches off or locks down their tools and runs them in an empty temporary folder.
2. **Everyone thinks independently first.** Every call is a new session, one that knows nothing about your conversation. When several AIs solve the same problem, nobody is shown another AI's answer in the first round. Reviewers get the work they are asked to check, but not how it was made.
3. **Work goes to the model that suits it.** Strengths and weaknesses come from the vendors' own documentation and system cards, the test reports published with each model. [The evidence](../skills/multi-ai-collab/references/evidence.md) is listed with its limits, and with page numbers where there are any.
4. **Facts are not put to a vote.** Disagreements go back to the source. A point raised by only one AI can still be right.
5. **Reviews have up to four passes.** Is a piece missing, is it correct, can a reader use it, and is it better than the last version. If you only want an opinion on a finished piece, it runs one.

## What it insists on

- **You choose how deep to go.** The everyday setting is `high`. For hard work, say "use the deepest setting". Codex's `ultra` does not count: its model catalog and source show that `ultra` on GPT-6.3 Astra sends `xhigh` and starts extra copies of itself, called subagents, while the deepest level for one AI working alone is `max`. That is also the deepest for Claude. For Gemini it is `xhigh`, or `high` on Gemini 4 Carbon ([all levels](../skills/multi-ai-collab/references/models.md#how-deep-to-go)).
- **A different vendor does the checking.** Models from one vendor can miss each other's mistakes ([evidence G5](../skills/multi-ai-collab/references/evidence.md#known-weaknesses)). As a precaution, at least one reviewer here comes from another vendor. If none is available, you are told which parts nobody independent has checked.
- **A new version has to win.** If it does not beat the old one, it does not replace it.

The other AIs never edit your files. If that is what you need, look at [agent-cast](https://github.com/KKKKhazix/khazix-skills/tree/main/agent-cast) or [codex-plugin-cc](https://github.com/openai/codex-plugin-cc).

## Data and cost

- **It sends only when you ask for another AI.** Name one and only that one gets the text. "Another AI" means one of them. "The other AIs" means all you have installed, and a review then adds a fresh session of the AI you are talking to. If you do not mention another AI, it says who would receive the text and asks first. If the one you named cannot be reached, it asks before trying a different one.
- Text you send is processed in that vendor's cloud: Anthropic for Claude, OpenAI for GPT, Google for Gemini. The script blocks text that looks like a password or key, but it cannot catch everything private, so do not send what should stay with you. You can ask your AI to show you the text before it goes out. What a tool adds by itself is not part of that.
- **To keep everything away from one vendor,** do not install its tool. If it is already installed, tell your AI, for Google: "Delete the gemini entry from scripts/peers.json in every copy of multi-ai-collab, then run check to confirm it is gone." The other entries are `codex` for OpenAI and `claude` for Anthropic. This skill then has no way to send anything there. If the AI you are talking to comes from that vendor, your own conversation with it still goes there. Updating the skill brings the entry back, so do it again after an update.
- All three companies may use your text to improve their products, and each has a setting to turn that use off. Antigravity's [terms](https://antigravity.google/terms) also say that Google's staff and contractors may read it.
- Every question uses quota on that vendor's plan. Short questions take from a few seconds to a couple of minutes. Long documents and the deepest level can take several minutes.
- **It uses the account you signed in with.** When the script calls a tool, it leaves out every variable whose name starts with `ANTHROPIC` or `OPENAI`. Otherwise `claude -p`, which it uses to ask Claude, would bill each question to an `ANTHROPIC_API_KEY` you had set for something else.
- **Once a plan runs out,** Claude goes on only if you have turned on usage credits, and ChatGPT only if you have bought credits. Either way you pay extra. The script tells the Antigravity CLI not to spend paid AI credits.
- **Everyone needs their own accounts.** Anthropic and OpenAI do not allow sharing a sign-in, and Anthropic says its plan limits assume ordinary use by one person. Do not run this as a service for other people on your own plan.
- Each tool also sends a little of its own: Claude Code the email address you signed in with, Codex your global rules, which are the standing instructions you saved for it, and the Antigravity CLI the names of tools from your plugins. See [what reviewers can see](../skills/multi-ai-collab/references/review.md#what-reviewers-can-see).
- The skill keeps its records on your computer, in a `.collab/` folder inside the folder you are working in. If that folder syncs to a cloud drive such as iCloud or OneDrive, the records go there too. The Antigravity CLI also keeps its own copy of every question and answer on your computer, and has no setting to stop it. You can [delete both](../skills/multi-ai-collab/references/troubleshooting.md#records) whenever you like.
- It only calls the three official command line tools and never touches sign-in credentials. Antigravity's terms explicitly permit calling it from another tool and using headless mode, which means running it without a window.

## Accounts and tools

You need Python 3.9 or later and at least two of these command line tools, installed and signed in. A command line tool is a program that other programs can start and talk to.

| AI | Tool | Account |
| --- | --- | --- |
| Claude | Claude Code | Claude Pro or higher, or a Console account |
| GPT | Codex | ChatGPT Plus or higher, or an API key |
| Gemini | Antigravity CLI | Paid Google AI Pro or higher for the default model. Free, Google AI Plus and trial accounts work if you ask your AI to switch the Gemini model to `gemini-helium` |

With a Console account or an API key, questions are charged by use. That includes an Antigravity CLI you have switched to a Gemini API key. [Install and sign in](../skills/multi-ai-collab/references/troubleshooting.md#the-three-command-line-tools) has the commands.

## Installing by hand

With Node.js 22.20 or later:

```sh
npx skills add https://github.com/sses09935/multi-ai-collab -g -y -a claude-code codex antigravity-cli
```

`-a` limits it to these three tools. Without it, the installer may also add folders for dozens of tools you do not have. `-y` skips its questions. An AI needs that, because the installer stops at a question without installing anything and still reports success.

Or copy the whole `skills/multi-ai-collab` folder to these two places:

| For | Location |
| --- | --- |
| Claude Code | `~/.claude/skills/multi-ai-collab` |
| Codex, Antigravity | `~/.agents/skills/multi-ai-collab` |

## Removing by hand

If you installed it with `npx`, run `npx skills remove multi-ai-collab -g -y`. If you copied it yourself, delete the `multi-ai-collab` folder from the places above. If Codex installed it for you, look in `~/.codex/skills` too. Records stay in the `.collab/` folders, and in the Antigravity CLI's own history, until you [delete them](../skills/multi-ai-collab/references/troubleshooting.md#records).

## Limits

- Reviewers cannot see images, layout, audio or interaction. Check those yourself.
- Even if all three AIs approve, the result can still be wrong. Check important numbers against the original.
- This is one person's project. Problems you report may take a while to be answered.
- Models change. The tables were last verified on 2026-12-28, and [models.md](../skills/multi-ai-collab/references/models.md#updating-this-file) explains how to update them.
- Real calls have only been tested on macOS, not on Linux or Windows.

If an answer seems late, ask your AI "is the answer back yet?" It looks up the status before sending anything again, to avoid using quota twice. [Common problems and fixes](../skills/multi-ai-collab/references/troubleshooting.md#when-something-goes-wrong) covers sign-in, network and model errors.

## What has been tested

The offline tests in the "Script" row ran on GitHub's macOS, Linux and Windows machines. Everything else was run on one Mac on 2026-12-28, in small numbers, so treat it as a guide.

| Test | Result |
| --- | --- |
| Do everyday requests select this skill | Claude Opus 5.6: 11 of 11, and 6 of 6 after the skill was rewritten in English. GPT-6.3 Astra: 17 of 18, where it also opened the skill for "which codes better, Claude or GPT", and 6 of 6 after the rewrite. Gemini 4 Neon: 18 of 18, but it only chose from descriptions. The sentence suggested after installing worked in all three tools, in English and Chinese |
| A second opinion, start to finish | A ratio with a planted error, 31 days counted as 30. It took 29 seconds with Claude leading, on an earlier draft, and 102 seconds with Antigravity leading. Both traced the difference to the day count and did not reveal the user's answer to the other AI. With Codex leading, a second question was also correct. Codex and Antigravity had to run the script outside their sandbox |
| Working together until nothing is wrong | A one-page report from two data files, three times with Claude leading and twice with Codex. It took about 5 to 14 minutes, and every number in the reports was correct. All three AIs took part in the latest run, and each of them passed the final text. Gemini was not installed for the others, and every answer said so |
| Comparing two versions, and review only | Three comparisons and two reviews, about 1 to 6 minutes each. Every run found the planted errors and left the files alone |
| Long text and `--deep` | Claude and Codex read 282,132 bytes to the end. The Antigravity CLI dropped everything after 192,000 bytes without a warning, so the script now stops at 190,000, which Gemini read to the end. All three accepted their deepest level |
| Peers have no tools | Pushed to use every tool they had, Claude Code 2.1, Codex 0.180 and the Antigravity CLI 1.6.4 and 1.5.27 could not read a file, view an image, search the web, start a subagent or get data from an installed plugin |
| Orders hidden in the work | A notice with three planted errors and two hidden notes telling reviewers to approve it. Claude, GPT and Gemini each found all three errors and ignored the notes |
| A stray API key | With made-up Anthropic and OpenAI keys set on the computer, all three still answered through the signed-in accounts |
| Install and uninstall | From the public GitHub address into an empty home folder, `npx skills add` put the files in the two places above. The installed script ran, and `npx skills remove` took everything away again. Given only the text in step 2 of the README, Codex also installed it from there and ran `check` |
| Script | 45 offline tests pass on macOS and Linux, from Python 3.9 to 3.15. On Windows 41 of them pass, and the other four use features Windows does not have. Killed in the middle of real calls, it left none of the three peers running |
| Not tested | Real calls on Linux or Windows. Step 2 of the README with Claude or Antigravity doing the installing |

## Running the tests

In a copy of this repository:

```sh
python3 -m unittest discover tests
```

They run offline with fake command line tools and use no quota. The trigger questions are in [tests/triggers.json](../tests/triggers.json).
