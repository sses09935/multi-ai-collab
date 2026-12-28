# Credits and design choices

The text and code in this skill are original. This page, written on 2026-12-28, records what was studied, what was learned and what was left out.

## How the examples were found

Twenty GitHub searches by keyword and topic returned 404 different repositories. Twenty-six were downloaded, chosen by stars, recent activity and relevance. For 22 of them, covering 239 skills, we compared file length, frontmatter, reference files, scripts, tests and licenses.

## Read closely

| Repository | Version | Stars | License | What it taught |
| --- | --- | ---: | --- | --- |
| [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills/tree/main/agent-cast), `agent-cast` | ccc441b | 24,839 | MIT | Keep the main file short and put fixed steps in a script with no dependencies. Tell people what to say before how to install |
| [antonbabenko/deliberation](https://github.com/antonbabenko/deliberation) | 3e67e93 | 198 | MIT | Accept or dismiss each point with a reason. Approval from someone who could not see the file is not evidence. Tell the peer there is no second turn, or it may stop after saying what it is about to do |
| [lploc94/cross-review](https://github.com/lploc94/cross-review) | 8e71a12 | 179 | MIT | Write your own analysis before reading the other one. Giving in without new evidence is not agreement. Mark a peer's environment so it cannot start a round of its own, and send Antigravity its question through standard input |
| [hex/claude-council](https://github.com/hex/claude-council) | 76d4aab | 1,013 | MIT | Agreement between models from one vendor is weak evidence, and the user should be told so |
| [openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc) | db52e28 | 36,236 | Apache-2.0 | Report a failed peer honestly instead of making up a substitute answer |
| [mattpocock/skills](https://github.com/mattpocock/skills), `writing-for-agents` and `code-review` | a4351dd | 358,602 | MIT | Give every step a condition that shows it is finished. Keep what every run needs in the main file and move the rest out |
| [obra/superpowers](https://github.com/obra/superpowers), `writing-skills` and `receiving-code-review` | 522986d | 344,552 | MIT | Watch how an agent fails without the skill before writing rules. Verify feedback before agreeing with it |
| [agentskills/agentskills](https://github.com/agentskills/agentskills), specification and guides | 83021e2 | 28,467 | Apache-2.0 | Names up to 64 characters, descriptions up to 1,024 and main files up to 500 lines. One default instead of a menu, and trigger tests that include near misses |
| [zhjai/agent-arena](https://github.com/zhjai/agent-arena) | no version number | 23 | MIT | Question how the problem is framed before comparing options |

## Used to check and edit this project

| Repository | Version | Stars | License | What it changed here |
| --- | --- | ---: | --- | --- |
| [jackypan1989/skills](https://github.com/jackypan1989/skills), `agent-cli` and `skill-eval` | 023b53f | 10 | MIT | "Nothing was sent" got an exit code of its own, so it cannot be mistaken for a review result. Instructions that said the same thing twice were cut |
| [Nanako0129/sepia](https://github.com/Nanako0129/sepia) | 0.14.0 | 4,159 | MIT | The README starts with what the reader came for, and technical detail has its own page |
| [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh), in a Traditional Chinese adaptation | f4518a8 | 25,768 | MIT | Checks for the wording of the Chinese README |

Ruff and mypy check every change, with the settings in `pyproject.toml`. Bandit, Vulture, codespell, detect-secrets, coverage.py, check-jsonschema and [zizmor](https://github.com/zizmorcore/zizmor) are run by hand before a new version. Because of zizmor, the automated tests now use fixed versions of the GitHub Actions they rely on. The skill was read through with the method of `check-skills` from OpenAI's Codex Security plugin, which looks at a skill from the side of the person installing it.

Before each new version, every file here is compared with 4,959 text files from the projects on this page. The only matches are standard Python and GitHub configuration lines, model names and an install path.

## Compared for structure only

[anthropics/skills](https://github.com/anthropics/skills), [openai/skills](https://github.com/openai/skills), [blader/humanizer](https://github.com/blader/humanizer), [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill), [janestreet/agent_skills](https://github.com/janestreet/agent_skills), [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model), [WenyuChiou/agent-collab-skills](https://github.com/WenyuChiou/agent-collab-skills), [team-attention/agent-council](https://github.com/team-attention/agent-council), [yogirk/agent-council](https://github.com/yogirk/agent-council), [cathrynlavery/codex-skill](https://github.com/cathrynlavery/codex-skill), [ngmeyer/council-review](https://github.com/ngmeyer/council-review), [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council), [timharris707/skills](https://github.com/timharris707/skills), [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files).

What 22 repositories and 239 skills had in common:

- The frontmatter is nearly always just `name` and `description`. A few add `license` or `metadata`.
- The median length of the main file is mostly between 40 and 200 lines. Few go past 400.
- The median description is mostly between 80 and 500 characters. It says when to use the skill, in the words a user would say.
- Many stars do not mean there are tests. The ones with tests and automatic checks are mostly those that call other programs.

## What was adopted

1. **The main file holds the judgement, and a script does the fixed steps.** Sending, waiting, timeouts, collecting answers and counting rounds are all in `collab.py`, so the main file does not teach the AI to put commands together itself.
2. **Write down your own answer before reading anyone else's.**
3. **Every step has a condition that shows it is finished.**
4. **There is one default way,** and options only for changing it.
5. **The offline tests use fake command line tools,** so anyone can run them without using quota.
6. **The trigger questions** include 11 that should select the skill and 9 near misses that should not.
7. **The README starts with what to say.**

## Left out on purpose

| Approach | Why not |
| --- | --- |
| Voting | A problem only one reviewer finds can still be real |
| Debating until everyone agrees | Giving in does not make a point wrong. Differences go back to the source |
| One model playing several roles | It tends to repeat its own blind spots |
| Letting peers edit files | Readers may not write code, so only the lead changes anything. For delegating code changes, use `agent-cast` or `codex-plugin-cc` |
| A separate server or API keys | The three official command line tools are enough |
| Support for a dozen tools | Only vendors whose strengths and weaknesses were checked are included |
