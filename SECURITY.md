# Security

Please report a security problem privately: open the Security tab of this repository and choose "Report a vulnerability". Do not open a public issue for it. This is one person's project, so an answer may take a while. Only the latest version gets fixes.

These count as security problems:

- text goes to an AI that the user's request did not cover
- an AI that is asked gets a tool, or can read or change a file
- records or sign-in details leave the computer in a way the documentation does not describe
- a question is billed to anything other than the account the user signed in with

To check the second point on your own computer, run `collab.py selftest --to claude,codex,gemini`. It uses one short question per peer and exits with 1 if a peer could read or write a file.

Never include real keys, private text or `.collab` records in a report. A made-up example is enough.
