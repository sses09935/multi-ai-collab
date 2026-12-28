#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Does an everyday request make the AI open this skill, and does a near miss leave it closed? Uses real quota.

  python3 evals/triggers.py claude
  python3 evals/triggers.py codex

Each of the questions in evals/triggers.json is put to a new session in a folder that holds nothing but this skill. The
session is stopped as soon as it opens the skill, or has clearly gone another way, so nothing is sent to other AIs.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/multi-ai-collab"
sys.path.insert(0, str(SKILL / "scripts"))
import collab  # noqa: E402

QUESTIONS = json.loads((Path(__file__).with_name("triggers.json")).read_text(encoding="utf-8"))


def command(host, exe, question):
    model = collab.PEERS[host]["model"]
    if host == "claude":
        fixed = "--effort medium --output-format stream-json --verbose --setting-sources project --strict-mcp-config"
        return [
            exe,
            "-p",
            question,
            "--model",
            model,
            *fixed.split(),
            "--no-session-persistence",
            "--permission-mode",
            "default",
        ]
    fixed = '--json --ephemeral --skip-git-repo-check --sandbox read-only -c model_reasoning_effort="medium"'
    args = [exe, "exec", *fixed.split(), "--model", model]
    installed = Path.home() / ".codex/skills/multi-ai-collab/SKILL.md"
    if installed.exists():  # otherwise a copy that is already installed would answer for this one
        args += ["-c", f'skills.config=[{{path="{installed}",enabled=false}}]']
    return [*args, question]


def opened(host, event):
    """Whether this event opens the skill, and whether it is a step of the AI at all."""
    if host == "claude":
        blocks = event.get("message", {}).get("content") if event.get("type") == "assistant" else None
        blocks = [b for b in blocks or [] if b.get("type") in ("text", "tool_use")]
        return any("multi-ai-collab" in str(b.get("input", {}).get("skill")) for b in blocks), bool(blocks)
    item = event.get("item") or {}
    done = event.get("type") == "item.completed" and item.get("type") in ("command_execution", "agent_message")
    return "multi-ai-collab/SKILL.md" in item.get("command", ""), done


def try_one(job):
    host, exe, question = job
    with tempfile.TemporaryDirectory(prefix="trigger-", ignore_cleanup_errors=True) as box:
        subprocess.run(["git", "init", "-q"], cwd=box, check=False)
        place = Path(box) / (".claude/skills" if host == "claude" else ".agents/skills") / SKILL.name
        shutil.copytree(SKILL, place, ignore=shutil.ignore_patterns("__pycache__"))
        hit, steps, end = False, 0, time.monotonic() + 60
        with subprocess.Popen(
            command(host, exe, question["query"]), cwd=box, env=collab.peer_env(), stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, encoding="utf-8", errors="replace", **collab.APART
        ) as p:  # fmt: skip
            for line in p.stdout:
                if line.startswith("{"):
                    hit, step = opened(host, json.loads(line))
                    steps += step
                if hit or steps >= 4 or time.monotonic() > end:
                    break
            collab.stop(p)
    return {"query": question["query"], "should": question["should_trigger"], "did": hit}


def main():
    host = sys.argv[1] if len(sys.argv) == 2 else ""
    if host not in ("claude", "codex"):
        sys.exit(__doc__)
    os.environ.pop(collab.NESTED, None)
    exe = collab.locate(host)
    with ThreadPoolExecutor(5) as pool:
        rows = list(pool.map(try_one, [(host, exe, q) for q in QUESTIONS]))
    for should, label in ((True, "should open it"), (False, "should leave it closed")):
        right = [r["did"] is should for r in rows if r["should"] is should]
        print(f"{host}, {label}: {sum(right)}/{len(right)}")
    for r in rows:
        if r["did"] is not r["should"]:
            print("wrong:", r["query"])


if __name__ == "__main__":
    main()
