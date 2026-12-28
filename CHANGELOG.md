# Changelog

The install commands in the README name a version, so nothing changes on your computer until you install a newer one.

## 0.2.0 (2026-12-28)

Security

- `selftest` asks a peer to read and write a file, which must fail. `check` and every call warn when a tool has a version nobody has tested, because an update could bring a new tool that is on by default.
- More secrets are stopped before sending: `DB_PASS=`, `TOKEN=` and `GITHUB_TOKEN=` without a known beginning, `clientSecret`, `dbPassword`, and passwords with a `$` in them.

Changed

- The Claude model is named exactly, like the other two. The alias `opus` would have moved on to a model this skill does not describe.
- The installed skill says which version it is, and so does `collab.py --version`.

For people working on this repository

- `evals/` holds texts with planted mistakes and measures what a second reviewer adds. In these texts another vendor found hardly more than a second new session of the same one, and the documents now say so.
- Ruff and mypy run on every change. New tests compare the two languages, the evidence codes, the links and the version numbers.

## 0.1.0 (2026-12-28)

First public version: ask one question, work together, four review passes and a blind old-versus-new comparison. It was not tagged. These were fixed on its first day, most of them before the repository became public:

Security

- A question to Claude could be billed to an `ANTHROPIC_API_KEY` found on the computer instead of using the plan.
- A file in the current folder with the name of one of the tools, or of a Python module, could be run.
- Some texts made the check for passwords and keys run for minutes.
- Names such as `DB_PASSWORD`, passwords inside links and bearer tokens were not caught.

Fixed

- On Windows, asking for the status could interrupt a running call.
- A plan that had run out was reported like an expired sign-in.
- The install and remove commands stopped at a question when an AI ran them, and still reported success.
