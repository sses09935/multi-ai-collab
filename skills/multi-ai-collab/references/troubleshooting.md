# Installing, signing in and fixing problems

## The three command line tools

You need at least two. A desktop app and its command line tool usually sign in separately, and using a chat website is not enough.

| Tool | Account | Sign in | Documentation |
| --- | --- | --- | --- |
| Claude Code | Claude Pro or higher, or a Console account | `claude auth login` | [Setup](https://code.claude.com/docs/en/setup) |
| Codex | ChatGPT Plus or higher, or an API key | `codex login` | [CLI](https://learn.chatgpt.com/docs/codex/cli) |
| Antigravity CLI | Paid Google AI Pro or higher for the default model. Free, Google AI Plus and trial accounts can use `gemini-helium`: change `model` in `scripts/peers.json` | `agy login` | [Getting started](https://antigravity.google/docs/getting-started/) |

| To install | On macOS or Linux | On Windows, in PowerShell |
| --- | --- | --- |
| Claude Code | `curl -fsSL https://claude.ai/install.sh \| bash` | `irm https://claude.ai/install.ps1 \| iex` |
| Codex | `curl -fsSL https://chatgpt.com/codex/install.sh \| sh` | `powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 \| iex"` |
| Antigravity CLI | `curl -fsSL https://antigravity.google/cli/install.sh \| bash` | `irm https://antigravity.google/cli/install.ps1 \| iex` |

These are the vendors' own installers, checked on 2026-12-28. If a command does not work, use the one on the documentation page.

The user installs and signs in, or clearly agrees first. Never sign in for them or move credentials into another program.

The script ignores `ANTHROPIC_…` and `OPENAI_…` variables, so that a key set for something else is never billed. A user who wants to pay by use signs in that way instead, with `claude auth login --console` or `codex login --with-api-key`, and then every question costs money.

## When something goes wrong

Follow what the message says, and the `next` field that `check` and `status` print. Every failure ends with `if signed out, run: …`. That part is always added, so go by what comes before it.

| You see | Do this |
| --- | --- |
| `check` shows `"found": false` | The tool is not installed, not on `PATH` or hidden by a sandbox. Run `check` outside the sandbox first. If the tool is somewhere else, add its path to `find` in `scripts/peers.json` |
| `check` shows `"signed_in": null` | It could not tell. If the user agrees, send a short question to find out. Antigravity CLI 1.5.27 and older, such as the copy inside some versions of the Gemini app, have no `agy login`, so install the current version with the command above |
| A warning that nobody has checked this version | The tool was updated after this skill was tested. Run `selftest --to` that peer once. If it passes, the version is noted in `peers.json`. Only the first two numbers of a version count, so small updates do not bring this message back |
| `selftest` says `TOOLS ARE ON` | That peer can still use files on this computer. Send it nothing, use the other peers, and look for a newer version of this skill |
| `failed`, and it says not signed in, not logged in or 401 | The sign-in expired. Ask the user to run the command at the end of the message |
| `failed`, with a message about a limit, quota or 429 | That vendor's plan is used up for now. Tell the user, with the reset time if the message gives one. Go on with the other peers or wait. Ask before anything that costs extra. `agy usage` shows what is left on Antigravity without using any |
| `failed`, with a message about the model or effort | It was renamed, is not supported or is not in the user's plan. See [Updating this file](models.md#updating-this-file) and change `peers.json`. OpenAI is still rolling out GPT-6.3 Astra, so a plan without it can use `gpt-6.2-sol` |
| `failed`, `stopped after … seconds` | The peer was stopped. Send again with a longer `--wait`, or make the question smaller |
| `Not sent: …` | Nothing went out, and the message says why. If a passage only looks like a password or key, reword it. If the work is the same as last time, change it or add evidence with `--source` |
| `status` shows `running` | Wait for the original command. Do not send again |
| `status` shows `interrupted` or `abandoned` | The command was cut off. Look at what it printed first, because an answer may be there. If not, follow its `next` field, then send again in the background |
| No network or connection refused | A sandbox is probably blocking it. Use your app's approval step to run the same command outside |

If the user named a peer that stays unavailable, do the parts that do not need it and say what is missing. Ask before sending the text to a different vendor.

## Removing this skill

Show the user what you are about to delete, and ask first.

- If `npx skills` installed it, run `npx skills remove multi-ai-collab -g -y`.
- Otherwise delete the `multi-ai-collab` folder in `~/.claude/skills`, `~/.agents/skills` and `~/.codex/skills`, wherever there is one. Codex's own installer uses the last of these.

Keep the records unless the user wants them gone too. Leave the command line tools, the apps and Python alone, because other things may need them.

## Records

Answers are in `.collab/ask-…` and review rounds in `.collab/reviews/`, in the current folder. They contain parts of the work. Each of these folders gets a `.gitignore`, so they stay out of commits. If the folder you work in syncs to a cloud drive, the records go there too. They can be deleted at any time. Show the user the list first.

The Antigravity CLI also keeps its own copy of every question and answer on the user's computer, about 0.5 MB each, and has no setting to stop it. Claude Code and Codex are told not to.

```sh
agy conversations list
agy conversations clean --dry-run <id>
agy conversations clean --dry-run --older-than 30d
```

The first command lists the copies. The other two show what would be deleted, and delete it when run without `--dry-run`. `--older-than` also matches conversations the user started, so show the list and ask first.
