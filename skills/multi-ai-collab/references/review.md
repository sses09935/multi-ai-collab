# Reviewing a finished piece

Each reviewer opens a new session, without knowing how the work was made, and judges it. Reviewers look at four things only: the content is correct, the task's requirements are met, it is consistent, and a reader can act on it. Style and personal taste do not count.

How much to run depends on what the user asked for:

| Asked for | Run | Then |
| --- | --- | --- |
| An opinion | `content` once | Check the findings against the source and report them. Leave the files alone |
| Which version is better | `compare` once | The same |
| Work done together, nothing more | `content` once | Fix what holds up, check the fixes yourself and report |
| Improvement, or work until nothing is wrong | Every pass that applies, in order | Fix and review again until it passes |

Contents: [Four passes](#four-passes-in-order) · [Before sending](#before-sending) · [After the replies](#after-the-replies) · [When to stop](#when-to-stop) · [What reviewers can see](#what-reviewers-can-see)

## Four passes, in order

Go one pass at a time and finish the fixes before starting the next, so that a missing section is not lost among small corrections.

| Pass | Question | Also give | Skip when |
| --- | --- | --- | --- |
| `--kind overall` | Is a part of the previous version missing? Is everything the task asked for there? | `--source` with the previous version or its outline | The piece is short or there is no previous version. Then `content` covers the task's requirements |
| `--kind content` | Is it correct and consistent? | `--source` with the facts, item by item | Never, except when only comparing |
| `--kind reader` | Can someone with only this document do three things a reader needs? | A separate question sheet as `--task`, without answers | It is not something people act on |
| `--kind compare` | With names hidden and the order alternating between reviewers, which version serves the reader better? | `--file` for the new version, `--old` for the previous one | There is no previous version |

```sh
python3 <skill>/scripts/collab.py review "report content chapter 2" --to codex,gemini --kind content --task task.md --file chapter2.md --source facts.md figures.md
python3 <skill>/scripts/collab.py review "report content chapter 2" --show
```

- **Reviewers** are the peers the request covers, as set out under "Who may receive it" in SKILL.md. Name them with `--to`. A new session of your own vendor can be one of them, because it has not seen this conversation. At least one should come from another vendor, because models can miss mistakes made by their own vendor's models ([why](models.md#independent-review)). Add `--deep` for a closer look. For research design or very long documents, if Gemini is one of them, add `--model gemini=gemini-4-carbon --effort gemini=high`.
- **`--task`** says who the work is for, what it must do and what counts as good. Without a task brief, a few lines are enough. The script adds the review instructions itself.
- **Name** the review "work, pass, part". Reviewers see the name, so leave people and clients out of it. Use the same name each round, because rounds are counted by name.
- **Format** must be plain text. Convert Word, PDF and slides first. Review long work by chapter and check numbers that cross chapters yourself.
- **Exit codes:** 0 means everyone passed it or the new version won, 1 means it needs work or the new version did not win, 2 means someone did not answer and the round does not count, 4 means nothing was sent and the message says why. `--show` always returns 0.

## Before sending

- **The work:** remove the author's name and personal details. For `compare`, also remove whatever shows which version is newer, such as version names, edit dates and signatures. Keep dates that are part of the content. Give `compare` its own `--task` with what both versions should do, without saying what either one lacks or what was changed. If you send only part, say in the task what was left out. Add the opening of the page it comes from if the user has allowed that to be sent.
- **Text that must not leave** cannot be reviewed by others. Go through it again yourself and tell the user there was no outside review.
- **The sources:** list the facts one by one, with what was checked and the result. Every number in the work should be traceable, or reviewers will mark correct content as wrong.
- **Work with a right answer to find,** such as calculations: before the `content` pass, `ask` each reviewer the question with the raw material only, without your results. Then review once per vendor, so that nobody sees another one's answer: `--to codex --source facts.md codex-answer.md`, with the vendor at the end of the review name. The round is complete when every one of them has answered, and passed when all of them pass it. Skip this for editing, layout and code changes.
- **The question sheet for `reader`:** start with one line on who the reader is. Use the reader's own words, not sentences from the work. Include one or two questions the work may not answer. Do not send the task brief here, because it gives the answers away.

## After the replies

1. **Check every point against the source.** If you are improving the work, change what holds up. Leave what does not, and note why. A point raised by one reviewer may still be right, so do not count votes.
2. **If several raise the same point and you cannot find it, check what you sent.** Leave a table out and everyone will say something is missing.
3. **If a reviewer misread something, ask whether the work was unclear** before dismissing it.
4. **Look for the whole class.** Find every place with the same problem. If you are improving the work, change them together. If not, report them.
5. **Do not mention earlier comments or how many rounds there have been,** or the next reviewer is no longer a fresh reader.

Keep one line per point: who raised it, what you found, whether you used it, where else it applied, what changed. If you change a few places after it has passed, review those places as a separate piece.

If a reviewer also helped make the work, let it review as usual, and follow [Independent review](models.md#independent-review) for the points it raises.

## When to stop

For a single run, report and stop. Run it again only if a reviewer did not answer. The table is for work that is to be improved or has to pass.

| Situation | Do this |
| --- | --- |
| Everyone passed every pass that applies. If there is an old version, the new one also won | Done. Check any weakness that two or more reviewers named. Fix it and review that part again only if it holds up and affects one of the four things. Otherwise report it |
| The new version did not win | Keep the old one. The points that hold up are the next round's work. If none hold up, or after two losses in a row, stay with the old version and tell the user why |
| A named reviewer did not answer | The round does not count. If it stays unreachable, say who is missing and never write that all of them passed it |
| No available vendor is independent of a part, for example because the only peer wrote it | Let that vendor review it in a new session and check it against the source yourself. Report that part as not independently reviewed |
| You checked the remaining points and none hold up | Do not change the work, and do not pass it yourself. For `overall` and `content`, add the evidence to `--source` and review again. For `reader` and `compare`, evidence would give the answer away, so do not run that pass again. Go on to the next one, and report the points as unresolved with your reasons |
| Five rounds without passing, or the same problem keeps returning | Ask the user whether to go on, then add `--more`. Do not continue under a new name |

## What reviewers can see

Text only. Check images, layout, audio and interaction yourself, and do not report that everyone looked at them.

Reviewers receive no history, no conversation and no earlier comments, and their tools are off. Each vendor's own program may still add something:

- **Claude:** the date, the system environment and the signed-in email address. The user's `CLAUDE.md`, skills and memory are left out.
- **Codex:** the user's global `AGENTS.md`, the date and the system environment. Skills and memory are left out.
- **Antigravity:** the date and time, the model setting and the names of tools from installed plugins, which it cannot use. The user's global rules, skills and memory are left out.

If a reviewer objects only because of one of those rules, decide whether it matters for this piece.
