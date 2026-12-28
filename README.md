# multi-ai-collab

**English** · [繁體中文](README.zh-TW.md)

Lets the AI you already use ask the others, then check what they say before it answers you.

AI can be wrong and still sound sure of itself. An AI from another company has a chance of catching what the first one missed. You don't have to paste the same question into three places. You just ask the AI you normally talk to.

It's a "skill", a set of working instructions you install into your AI. Once it's in, Claude, ChatGPT and Gemini can help each other and check each other's work. You don't need all three. Two are enough. You use it in an app on your computer, not in a chat on a web page.

## What you can do with it

| You say | What it does |
| --- | --- |
| "Have another AI work this out too" | Has another AI work it out from scratch. If the two answers differ, you find out at which step they split |
| "Get all three AIs on this report until it holds up" | Shares out the work, then has all three look for mistakes and fixes the ones that turn out to be real |
| "Ask the other AIs if the new version is really better" | Has each AI pick one and say why, without telling them which is newer |
| "What does Gemini think?" | Asks for you, and checks the answer before passing it on |

## What it looks like

Someone rewrote a notice about a library book sale and wants to know if the new version is better:

> **You:** Is notice-new.md really better than notice-old.md? Ask the other AIs, I want an unbiased answer.
>
> **Claude:** No, the new notice isn't better as it stands. Codex (GPT), Gemini and a fresh Claude session each picked the old one, without being told which version was newer.
>
> 1. **The date is wrong.** It says "Saturday 15 November 2026", but the 15th is a Sunday.
> 2. **The wheelchair directions are gone.** A wheelchair user could get stuck at the entrance.
>
> Use the old one for now. The new layout would be the better notice once the date is fixed and the wheelchair line is back. I didn't change either notice.

This is a real conversation from 2026-12-28, shortened. We had planted both mistakes to see whether they would be caught.

## Getting started

### 1. See which accounts you have

You need at least two:

| AI | Plan you need | App for your computer | Once it's open, switch to |
| --- | --- | --- | --- |
| Claude | Claude Pro or higher | [Claude for desktop](https://claude.com/download) | Code, at the top of the sidebar |
| GPT (ChatGPT) | ChatGPT Plus or higher | [ChatGPT for desktop](https://chatgpt.com/download/) | Codex, in the sidebar menu |
| Gemini | A free Google account is enough, with a lighter model. Paid Google AI Pro or higher gets a stronger one | [Antigravity](https://antigravity.google/download) | Nothing to switch |

Pick one app that you have an account for, install it and sign in. That's all you need to go on. You don't need the other company's app. In the next step, your AI helps you install a small free tool that lets it ask that company's AI.

This has been used for real on a Mac. On Windows and Linux only the automated tests have run, so you may hit problems there.

### 2. Paste this in

Switch to the place in the last column, then start a new conversation there. Don't use the ordinary chat window. If the app asks where to run, choose this computer (Local), not Cloud. If it asks for a folder, make a new empty one for it. The answers from the other AIs are kept in it.

Then paste the whole text below. You don't need to open the link or have a GitHub account. If you want to use Gemini and don't have a paid Google AI Pro or Ultra plan, add this at the end before you send it: "I don't have a paid Google AI Pro or Ultra plan, so use a lighter Gemini model."

```text
Install this skill: https://github.com/sses09935/multi-ai-collab/tree/v0.2.0
Then run its check command to see which AIs are available. Two are enough.
If Python 3.9+ or a tool I need is missing, ask me before installing it
and walk me through signing in.
```

Your AI looks at what your computer is missing and asks before it installs anything else. The app will also ask before it runs a command. If you don't understand one, ask your AI what it does before you allow it. It may mention Python, which is a free program the skill needs in order to run. You do the signing in yourself, and your AI never needs a password. For the company whose app you already use, you may have to sign in once more.

### 3. Try it

Start another new conversation in the same place and ask: "Show me which AIs can work together." It lists the ones that are ready.

The skill stays at the version you installed. To get a newer one, come back to this page now and then and paste the text from step 2 again. An update puts every setting back to how it came, so repeat any change you asked for, such as leaving one company out.

From then on, this is where you ask for the others, for example: "Have another AI work out this bill too." To choose which one, name it, such as GPT or Gemini.

Whichever app you opened, that company's AI is the one you're talking to. In ChatGPT you're already talking to GPT, so the others are Gemini and Claude. To start from a different app instead, do step 2 again in that app. The skill doesn't work in a chat on a web page.

## Before you use it

- Whatever you ask another AI goes to the company behind it. The company may use it to improve its products, and in some cases people there may read it. You can turn off that use in your settings with them. Don't use this for anything that has to stay private, such as medical records, other people's personal details or confidential work documents.
- It asks another AI only when you say so. If you don't mention one, it tells you who would get the text and waits for your answer.
- Every question uses a little of your plan with that company. Short ones take from a few seconds to a couple of minutes, and long documents can take several minutes. If it seems slow, ask "is the answer back yet?" Asking the question again would use your plan twice. "Until it holds up" means many questions back and forth. In our tests it took 5 to 14 minutes and used more of the plan.
- Once a plan runs out, asking again costs extra money if you've turned on usage credits with Claude or bought credits with ChatGPT. This skill never uses Gemini's paid credits.
- One other AI is usually enough. We planted mistakes in test documents, and a single AI seeing them for the first time found nearly all of them. Asking one more rarely turned up anything new, and it uses more of your plans.
- Three AIs can all say it's fine and still be wrong. Check the numbers that matter against the original yourself.
- They only see text. Pictures, layout and sound are up to you.

[The details page](docs/DETAILS.md#data-and-cost) says where your text goes, how to keep it away from one company and where the records are kept.

## If you don't want it any more

In the place where you installed it (Code, Codex or Antigravity), say: "Remove multi-ai-collab from this computer, however it was installed, and keep the old records."

The records are the answers and reviews from the other AIs, kept on your computer. The small tool used for Gemini also keeps its own copy of the questions and answers. If you want those gone too, say: "Delete the records as well, but show me the list first." The apps, the small tools and Python stay where they are.

## If you want to know more

- [Details](docs/DETAILS.md): how it works, data and cost, what has been tested, and installing it by hand
- [Measurements](evals/README.md): how many planted mistakes one AI finds, and how many two find together
- [Installing, signing in and fixing problems](skills/multi-ai-collab/references/troubleshooting.md): it won't install, no answer comes back, your plan has run out
- [The instructions your AI follows](skills/multi-ai-collab/SKILL.md), also [in Traditional Chinese](docs/zh-TW/SKILL.md)
- [Report a problem](https://github.com/sses09935/multi-ai-collab/issues): this is one person's project, so an answer may take a while. You need a free GitHub account to post, and everyone can read it, so leave out personal details, keys and your records. For a security problem, see [SECURITY.md](SECURITY.md)
- [Credits](docs/CREDITS.md): whose work this learned from

## Contributors

| Who | What they did |
| --- | --- |
| [Claude](https://github.com/claude) | Wrote the text and code and ran the tests. New sessions of it also reviewed every round |
| [Codex](https://github.com/codex) | Reviewed the text and code in every round and raised most of the problems |
| [Gemini](https://github.com/google-gemini) | Reviewed the text and code and led some of the test runs |

The table lists the AIs used to make this, not the companies behind them. [@sses09935](https://github.com/sses09935) set the goals and made the decisions. All three AIs are co-authors of every commit. GitHub's own Contributors page lists only personal accounts. The link for Gemini goes to Google's organization, so Gemini is not on that page.

## License

[Apache-2.0](LICENSE). You can use, change and share it for free, on the terms in that file.

This is an independent personal project. It isn't affiliated with or endorsed by Anthropic, OpenAI or Google. Product names belong to their owners.
