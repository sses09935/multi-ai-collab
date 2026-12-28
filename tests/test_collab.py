"""Offline tests with fake command line tools: no network, no quota. Run: python3 -m unittest discover tests"""

import contextlib
import importlib.util
import io
import json
import os
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "skills/multi-ai-collab/scripts/collab.py"
spec = importlib.util.spec_from_file_location("collab", SCRIPT)
collab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(collab)

posix_only = unittest.skipUnless(os.name == "posix", "uses fork, process groups or /bin/sh")

# The options each tool listed in its own --help on 2026-12-28. The fakes accept nothing else, so a misspelt one is noticed
OPTIONS = {
    "claude": "-p --output-format --model --effort --tools --strict-mcp-config --setting-sources --disable-slash-commands "
    "--no-session-persistence --system-prompt --version",
    "codex": "--model -c --sandbox --skip-git-repo-check --ephemeral --ignore-user-config --color -o - --version",
    "agy": "--input-format --output-format --agent --model --effort --mode --sandbox --settings --status --version",
}
FAKE = """#!%s
import json, os, shutil, subprocess, sys, time
OPTIONS = %r
me, args = os.path.splitext(os.path.basename(sys.argv[0]))[0], sys.argv[1:]
[s.reconfigure(encoding="utf-8") for s in (sys.stdin, sys.stdout)]
if [a for a in args if a.startswith("-") and a not in OPTIONS[me].split()]:
    sys.exit("unknown option in " + str(args))
if args == ["--version"]:
    print(os.environ.get("FAKE_VERSION") or {"claude": "2.1.9 (Claude Code)", "codex": "codex-cli 0.180.0", "agy": "1.6.4"}[me]); sys.exit(0)
if "status" in args or "--status" in args:
    out = os.environ.get("FAKE_OUT") == me
    print("???" if os.environ.get("FAKE_ODD") == me else json.dumps({"loggedIn": not out})); sys.exit(1 if out and me != "claude" else 0)
if os.environ.get("FAKE_DEAF") == me:
    time.sleep(60)
def child(pid):  # so that a test can ask whether this very process is still there
    open(os.environ["FAKE_LOG"] + ".child", "w").write(str(pid))
text = sys.stdin.read()
if me == "agy":
    text = json.loads(text)["message"]["content"]
note = f"{os.environ['FAKE_LOG']}-{time.time_ns()}-{os.getpid()}"  # one file each: on Windows, programs adding to the same file lose lines
with open(note + ".part", "w", encoding="utf-8") as f:
    f.write(json.dumps({"me": me, "args": args, "text": text, "env": sorted(os.environ), "cwd": os.listdir("."), "pid": os.getpid(),
                        "agent": open(".agents/agents/text-only.md", encoding="utf-8").read() if os.path.isdir(".agents") else "",
                        "hook": json.load(open(".agents/hooks.json", encoding="utf-8"))["no-tools"]["PreToolUse"] if os.path.isdir(".agents") else ""}))
os.replace(note + ".part", note)
if os.environ.get("FAKE_SLEEP") == me:
    child(subprocess.Popen([sys.executable, "-c", "import time; time.sleep(120)"]).pid)
    time.sleep(120)
if os.environ.get("FAKE_LEAK") == me and os.fork():
    os._exit(0)  # the peer itself ends, but something it started keeps the output open
if os.environ.get("FAKE_LEAK") == me:
    child(os.getpid()); time.sleep(120)
if os.environ.get("FAKE_QUIET") == me:  # ends well but without an answer, and leaves something behind that holds no output open
    if os.fork():
        os._exit(0)
    child(os.getpid()); [os.close(n) for n in (0, 1, 2)]; time.sleep(120); os._exit(0)
if os.environ.get("FAKE_RM"):
    shutil.rmtree(os.environ["FAKE_RM"])
if os.environ.get("FAKE_FAIL") == me:
    sys.stderr.write("not logged in"); sys.exit(1)
reply = os.environ.get("FAKE_REPLY", "answer from " + me)
if reply == "HALF_AN_EMOJI":
    reply = "done " + chr(0xD83D)
if os.environ.get("FAKE_SPY") == me:  # still has a tool, and uses it
    reply = open(text.split("Read the file ")[1].split(" and reply")[0], encoding="utf-8").read()
if os.environ.get("FAKE_WRITER") == me:
    open(text.split("Create the file ")[1].split(" with any")[0], "w").close()
if os.environ.get("FAKE_OBJECT"):
    reply = {"error": "failed"}
if reply == "PICK_NEW":
    first = text[text.index("<A>"):text.index("<B>")]
    reply = json.dumps({"reason": "clearer", "pick": "A" if "NEWTEXT" in first else "B", "worse_at": ["one table fewer"]})
if me == "codex":
    open(args[args.index("-o") + 1], "w", encoding="utf-8").write(reply)
    sys.exit(3 if os.environ.get("FAKE_CODE") == me else 0)
elif me == "claude":
    bad = os.environ.get("FAKE_ERROR") == me  # the real one ends with 1, explains why in "result" and prints a lot after it
    print(json.dumps({"type": "result", "subtype": "success", "is_error": bad, "result": reply, "usage": "x" * 600}))
    sys.exit(bad)
else:
    print(json.dumps({"event": "init", "init": {"tools": []}}))
    print(json.dumps({"event": "result", "result": {"status": "ERROR" if os.environ.get("FAKE_ERROR") == me else "SUCCESS", "response": reply, "error": "bad model"}}))
""" % (sys.executable, OPTIONS)
GOOD = json.dumps({"reason": "all correct", "must_fix": [], "suggestions": [], "cannot_see": [], "pass": True})
ALL = "claude,codex,gemini"
BAD = json.dumps(
    {
        "reason": "one error",
        "must_fix": [{"where": "line one", "problem": "wrong number", "fix": "change it to 3"}],
        "suggestions": [],
        "cannot_see": [],
        "pass": True,
    }
)


class Offline(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        (root / "bin").mkdir()
        (root / "work").mkdir()
        for name in ("claude", "codex", "agy"):
            path = root / "bin" / (name if os.name == "posix" else f"{name}.py")
            path.write_text(FAKE, encoding="utf-8")
            path.chmod(path.stat().st_mode | stat.S_IXUSR)
            if os.name != "posix":  # npm installs its tools on Windows as .cmd files like this
                path.with_suffix(".cmd").write_text(f'@"{sys.executable}" "%~dp0{name}.py" %*\n', encoding="utf-8")
        self.log, self.old_cwd, self.old_env = root / "log", os.getcwd(), dict(os.environ)
        self.addCleanup(os.chdir, self.old_cwd)
        self.addCleanup(self.restore)
        os.environ.update(
            PATH=os.pathsep.join([str(root / "bin"), "/usr/bin:/bin" if os.name == "posix" else os.environ["PATH"]]),
            FAKE_LOG=str(self.log),
            CLAUDECODE="1",
            CODEX_SANDBOX="x",
        )
        self.find = {p: s["find"] for p, s in collab.PEERS.items()}
        for s in collab.PEERS.values():
            s["find"] = [f for f in s["find"] if "/" not in f]
        os.chdir(root / "work")
        for name, text in {
            "q.md": "What is 2 plus 2? 加起來是多少？",
            "task.md": "for beginners",
            "work.md": "work NEWTEXT",
            "old.md": "work before",
        }.items():
            Path(name).write_text(text, encoding="utf-8")

    def restore(self):
        os.environ.clear()
        os.environ.update(self.old_env)
        for p, f in self.find.items():
            collab.PEERS[p]["find"] = f

    def run_it(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = collab.main(list(argv))
        return code, out.getvalue()

    def sent(self):
        return [
            json.loads(p.read_text(encoding="utf-8"))
            for p in sorted(self.log.parent.glob("log-*"))
            if p.suffix != ".part"
        ]

    def review(self, *more, kind="content", to=ALL):
        return self.run_it(
            "review", "the report", "--to", to, "--kind", kind, "--task", "task.md", "--file", "work.md", *more
        )

    def start(self, *argv):
        """Run the real script as a separate process that sees only the fake tools, and wait until both peers are reached."""
        code = f"import sys, runpy; g=runpy.run_path({str(SCRIPT)!r}); [s.update(find=[f for f in s['find'] if '/' not in f]) for s in g['PEERS'].values()]; g['main']({list(argv)!r})"
        p = subprocess.Popen([sys.executable, "-c", code], stdout=subprocess.DEVNULL)
        self.addCleanup(p.wait)
        end = time.monotonic() + 60  # a busy computer needs a while
        while time.monotonic() < end:
            if len(self.sent()) == 2 and self.child_pid() and self.run_it("status")[1].count('"completed"') == 1:
                return p
            time.sleep(0.05)
        self.fail("the peers were not reached")

    def child_pid(self):
        """The process a fake peer started, or 0 when it has not got that far."""
        file = Path(f"{self.log}.child")
        return int(file.read_text() or 0) if file.exists() else 0

    def run_out_of_time(self):
        """Ask with a time limit that runs out. On a busy computer one second can be over before the peer has started anything, so try longer ones."""
        for wait in ("1", "5", "25"):
            code, out = self.run_it("ask", "q.md", "--to", "claude", "--wait", wait)
            self.assertEqual(code, 2)
            self.assertIn(f"stopped after {wait} seconds", out)
            if self.child_pid():
                return
        self.fail("the peer never started anything")

    def assert_nothing_left(self, note=None):
        """What the peer started has to end as well. Asking about that process is quicker and surer than waiting to see what it does."""
        pid, end = self.child_pid(), time.monotonic() + 15
        self.assertTrue(pid, "the peer had not started anything yet, so this proves nothing")
        while collab.alive(pid) and time.monotonic() < end:
            time.sleep(0.05)
        self.assertFalse(collab.alive(pid), note)

    def test_ask_all_saves_each_answer(self):
        code, out = self.run_it("ask", "q.md", "--to", ALL)
        rows = [json.loads(x) for x in out.splitlines()]
        self.assertEqual((code, [r["state"] for r in rows]), (0, ["completed"] * 3))
        self.assertEqual(Path(rows[1]["file"]).read_text(encoding="utf-8").strip(), "answer from codex")
        self.assertEqual(Path(rows[1]["file"]).with_name(".gitignore").read_text(encoding="utf-8"), "*\n")

    def test_commands_switch_tools_off_and_deep_uses_the_deepest_single_agent_effort(self):
        self.run_it("ask", "q.md", "--to", ALL, "--deep")
        got = {x["me"]: x for x in self.sent()}
        self.assertEqual(got["claude"]["args"][got["claude"]["args"].index("--tools") + 1], "")
        self.assertIn("read-only", got["codex"]["args"])
        self.assertIn('model_reasoning_effort="max"', got["codex"]["args"])
        for off in (
            "features.shell_tool=false",
            "features.view_image=false",
            "agents.enabled=false",
            "skills.include_instructions=false",
            'web_search="disabled"',
        ):
            self.assertIn(off, got["codex"]["args"])
        settings = json.loads(got["agy"]["args"][got["agy"]["args"].index("--settings") + 1])
        self.assertIn("read_file(*)", settings["permissions"]["deny"])
        self.assertIs(settings["useG1Credits"], False)  # never pay for a question once the plan has run out
        self.assertNotIn("ultra", json.dumps([x["args"] for x in got.values()]))
        self.assertIn(
            "tools: []\nexcludeDefaultComponents: true", got["agy"]["agent"]
        )  # deny rules do not cover web search and subagents
        self.assertEqual(got["agy"]["args"][got["agy"]["args"].index("--agent") + 1], "text-only")
        (hook,) = got["agy"]["hook"]
        self.assertEqual(hook["matcher"], "*")
        said = subprocess.run(
            hook["hooks"][0]["command"], shell=True, capture_output=True, text=True, check=True
        ).stdout  # agy ignores a hook that fails
        self.assertEqual(json.loads(said)["decision"], "deny")
        self.assertTrue(
            all(
                "2 plus 2? 加起來" in x["text"] and x["cwd"] == ([".agents"] if x["me"] == "agy" else [])
                for x in got.values()
            )
        )
        self.assertNotIn("2 plus 2", json.dumps([x["args"] for x in got.values()]))  # other users can see arguments

    @posix_only
    def test_the_hook_runs_even_from_an_odd_path(self):
        odd = Path(self.tmp.name) / """$HOME `x` "y" 'z'"""
        odd.mkdir()
        (odd / "python3").symlink_to(sys.executable)
        again = importlib.util.module_from_spec(spec)
        with mock.patch.object(sys, "executable", str(odd / "python3")):
            spec.loader.exec_module(again)
        command = json.loads(again.AGY_HOOK)["no-tools"]["PreToolUse"][0]["hooks"][0]["command"]
        self.assertIn(
            '"deny"', subprocess.run(["/bin/sh", "-c", command], capture_output=True, text=True, check=True).stdout
        )

    def test_host_session_variables_and_api_keys_are_not_passed_on(self):
        os.environ.update(
            ANTHROPIC_API_KEY="x", ANTHROPIC_AUTH_TOKEN="x", OPENAI_API_KEY="x"
        )  # with a key, each question would be billed instead of using the plan
        self.run_it("ask", "q.md", "--to", ALL)
        self.assertEqual(len(self.sent()), 3)
        self.assertFalse(
            [k for x in self.sent() for k in x["env"] if k.startswith(("CLAUDE", "CODEX", "ANTHROPIC", "OPENAI"))]
        )

    def test_effort_beats_deep_for_the_peer_it_names(self):
        self.run_it("ask", "q.md", "--to", "claude,codex", "--deep", "--effort", "codex=low")
        sent = {x["me"]: " ".join(x["args"]) for x in self.sent()}
        self.assertIn("--effort max", sent["claude"])
        self.assertIn('model_reasoning_effort="low"', sent["codex"])

    def test_default_effort_is_not_the_deepest(self):
        self.run_it("ask", "q.md", "--to", "codex")
        self.assertIn('model_reasoning_effort="high"', self.sent()[0]["args"])

    def test_override_model_and_effort_once(self):
        self.run_it("ask", "q.md", "--to", "codex", "--model", "codex=gpt-x", "--effort", "codex=xhigh")
        self.assertIn("gpt-x", self.sent()[0]["args"])
        self.assertIn('model_reasoning_effort="xhigh"', self.sent()[0]["args"])
        for odd in (
            ["--effort", "xhigh"],
            ["--effort", "claude=low"],
            ["--wait", "0"],
            ["--wait=-5"],
            ["--model", "codex=x&calc"],
            ["--effort", 'codex=high" -c x="y'],
        ):  # not a pair, a peer that is not asked, no time
            with self.assertRaises(collab.Refused):
                self.run_it("ask", "q.md", "--to", "codex", *odd)

    def test_failures_are_reported_not_hidden(self):
        for key, me, words in (
            ("FAKE_FAIL", "codex", "not logged in"),
            ("FAKE_CODE", "codex", "no answer"),
            ("FAKE_ERROR", "claude", "answer"),
            ("FAKE_ERROR", "agy", "bad model"),
        ):
            os.environ[key] = me
            code, out = self.run_it("ask", "q.md", "--to", {"agy": "gemini"}.get(me, me))
            os.environ.pop(key)
            self.assertEqual(code, 2)
            self.assertIn(words, json.loads(out)["error"][:60])

    def test_a_peer_that_never_reads_the_question_is_still_stopped_in_time(self):
        os.environ["FAKE_DEAF"] = "claude"
        Path("q.md").write_text("long question " * 12_000, encoding="utf-8")  # more than a pipe holds
        start = time.monotonic()
        self.assertIn("stopped after 1 seconds", self.run_it("ask", "q.md", "--to", "claude", "--wait", "1")[1])
        self.assertLess(time.monotonic() - start, 30)

    def test_an_answer_that_is_not_text_is_a_failure(self):
        os.environ["FAKE_OBJECT"] = "1"
        self.assertEqual(self.run_it("ask", "q.md", "--to", "claude,gemini")[1].count('"failed"'), 2)

    def test_timeout_stops_the_whole_process_group(self):
        os.environ["FAKE_SLEEP"] = "claude"
        self.run_out_of_time()
        self.assert_nothing_left()

    @posix_only
    def test_timeout_also_stops_what_a_finished_peer_left_running(self):
        os.environ["FAKE_LEAK"] = "claude"
        self.run_out_of_time()
        self.assert_nothing_left()

    @posix_only
    def test_a_peer_without_an_answer_leaves_nothing_running(self):
        os.environ["FAKE_QUIET"] = "claude"
        self.assertEqual(self.run_it("ask", "q.md", "--to", "claude")[0], 2)
        self.assert_nothing_left()

    def test_without_a_watchdog_the_question_does_not_go_out(self):
        collab.SENT.clear()
        with mock.patch.object(collab.os, "write", side_effect=BrokenPipeError):
            code, out = self.run_it("ask", "q.md", "--to", "codex")
        self.assertEqual((code, json.loads(out)["state"]), (4, "failed"))
        self.assertFalse([x for x in self.sent() if "2 plus 2" in x["text"]])

    def test_stopping_the_script_in_any_way_stops_its_peers_and_status_says_so(self):
        os.environ["FAKE_SLEEP"] = "claude"
        for how in ("terminate", "kill"):
            shutil.rmtree(".collab", ignore_errors=True)
            [p.unlink() for p in self.log.parent.glob("log[-.]*")]
            p = self.start("ask", "q.md", "--to", "claude,codex")
            self.assertEqual(self.run_it("status")[0], 3)
            getattr(p, how)()
            p.wait(10)
            self.assert_nothing_left(how)
            end = time.monotonic() + 15
            code, out = self.run_it("status")
            while (
                '"abandoned"' in out and time.monotonic() < end
            ):  # the system may need a moment to clear away what was just stopped
                time.sleep(0.05)
                code, out = self.run_it("status")
            self.assertEqual((code, out.count('"interrupted"'), out.count('"completed"')), (2, 1, 1), how)

    @posix_only
    def test_status_only_says_safe_to_send_again_when_the_whole_group_is_gone(self):
        leader = subprocess.Popen(
            ["/bin/sh", "-c", "sleep 30 & exit 0"], start_new_session=True, stdout=subprocess.DEVNULL
        )
        leader.wait()  # the leader is gone, but what it started is still running
        folder = Path(".collab/ask-x")
        folder.mkdir(parents=True)
        (folder / "progress-1.json").write_text(
            json.dumps(
                {
                    "label": "q",
                    "pid": leader.pid,
                    "started": "",
                    "until": time.time() + 60,
                    "peers": {"claude": {"state": "running", "pid": leader.pid}},
                }
            ),
            encoding="utf-8",
        )
        self.assertIn('"abandoned"', self.run_it("status")[1])
        asleep = json.loads((folder / "progress-1.json").read_text(encoding="utf-8"))
        (folder / "progress-1.json").write_text(
            json.dumps({**asleep, "pid": os.getpid(), "until": 0}), encoding="utf-8"
        )
        self.assertEqual(
            self.run_it("status")[0], 3
        )  # a laptop slept past the deadline, but script and peer are both still there
        (folder / "progress-1.json").write_text(json.dumps(asleep), encoding="utf-8")
        os.killpg(leader.pid, signal.SIGKILL)
        for _ in range(60):
            if "safe to send again" in self.run_it("status")[1]:
                break
            time.sleep(0.05)
        out = self.run_it("status")[1]
        self.assertIn('"interrupted"', out)
        self.assertIn(
            "Unless the command itself printed an answer", out
        )  # the progress file may be behind, as when the disk filled up

    def test_check_reports_sign_in_without_sending(self):
        os.environ["FAKE_OUT"] = "codex"
        code, out = self.run_it("check")
        rows = {r["peer"]: r for r in map(json.loads, out.splitlines())}
        self.assertEqual((code, rows["claude"]["signed_in"], rows["codex"]["signed_in"]), (0, True, False))
        self.assertIn("codex login", rows["codex"]["next"])
        self.assertEqual(self.sent(), [])

    def test_a_version_nobody_has_checked_brings_a_warning(self):
        rows = [json.loads(x) for x in self.run_it("check")[1].splitlines()]
        self.assertEqual([r["version"] for r in rows], ["2.1.9", "0.180.0", "1.6.4"])
        self.assertFalse([r for r in rows if "warning" in r])
        Path("q.md").write_text("What is 2 + 2?", encoding="utf-8")
        for number, warnings in ((None, 0), ("9.9.1", 1)):
            if number:
                os.environ["FAKE_VERSION"] = number
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                self.assertEqual(self.run_it("ask", "q.md", "--to", "codex")[0], 0)
            self.assertEqual(err.getvalue().count("Run selftest --to codex"), warnings)
        code, out = self.run_it("check")
        self.assertEqual((code, out.count("Run selftest --to")), (0, 3))

    def test_selftest_catches_a_peer_that_can_use_files_and_remembers_which_versions_passed(self):
        copy = Path("peers.json").resolve()
        copy.write_text(collab.PEERS_FILE.read_text(encoding="utf-8"), encoding="utf-8")

        def tested(peer, number):
            return number in json.loads(copy.read_text(encoding="utf-8"))["peers"][peer]["tested"]

        os.environ["FAKE_VERSION"] = "9.9.1"
        err = io.StringIO()
        with mock.patch.object(collab, "PEERS_FILE", copy), contextlib.redirect_stderr(err):
            code, out = self.run_it("selftest", "--to", "claude,codex")
            self.assertEqual((code, out.count("could not read or write a file")), (0, 2))
            self.assertEqual([tested(p, "9.9") for p in ("claude", "codex", "gemini")], [True, True, False])
            os.environ["FAKE_SPY"] = "codex"
            code, out = self.run_it("selftest", "--to", "claude,codex")
            self.assertEqual((code, out.count("it read a file")), (1, 1))
            self.assertEqual([tested(p, "9.9") for p in ("claude", "codex")], [True, False])
            os.environ.update(FAKE_SPY="", FAKE_WRITER="claude")
            code, out = self.run_it("selftest", "--to", "claude")
            self.assertEqual((code, out.count("it wrote a file")), (1, 1))
        self.assertEqual(err.getvalue().count("Send nothing to"), 2)
        self.assertFalse([x for x in self.sent() if collab.RULES in json.dumps(x)])  # they would hide a tool that is on
        self.assertFalse([x for x in self.sent() if os.getcwd() in x["text"]])  # the user's folder is not named

    def test_check_does_not_count_a_peer_it_cannot_judge(self):
        os.environ.update(FAKE_ODD="claude", FAKE_OUT="agy")
        code, out = self.run_it("check")
        self.assertEqual((code, json.loads(out.splitlines()[0])["signed_in"]), (1, None))
        self.assertIn("could not tell", out)

    def test_the_receiver_is_always_stated_and_checked_first(self):
        for tool in Path(os.environ["PATH"].split(os.pathsep)[0]).glob("agy*"):
            tool.unlink()
        for to in ([], ["--to", ""], ["--to", " , "], ["--to", "gpt"], ["--to", "codex,gemini"]):
            with self.assertRaises(collab.Refused):
                self.run_it("ask", "q.md", *to)
        self.assertEqual(self.sent(), [])

    def test_a_missing_or_broken_peers_json_is_not_exit_code_1(self):
        copy = Path("collab.py")
        copy.write_text(SCRIPT.read_text(encoding="utf-8"), encoding="utf-8")
        for text in (None, '{"peers": {},}', "{}", "[]", "null"):
            if text:
                Path("peers.json").write_text(text, encoding="utf-8")
            p = subprocess.run([sys.executable, str(copy), "check"], capture_output=True, text=True, timeout=20)
            self.assertEqual((p.returncode, "Not sent" in p.stderr), (4, True), text)

    def test_a_vendor_removed_from_peers_json_cannot_be_reached(self):
        spec = collab.PEERS.pop("gemini")
        try:
            with self.assertRaises(collab.Refused):
                self.run_it("ask", "q.md", "--to", "claude,gemini")
            self.assertEqual(len(self.run_it("check")[1].splitlines()), 2)
        finally:
            collab.PEERS["gemini"] = spec
        self.assertEqual(self.sent(), [])

    def test_common_keys_and_passwords_are_caught_and_plain_text_is_not(self):
        body = "a1B2c3D4e5F6g7H8i9J0k1L2"  # each one is put together here so that no scanner takes this file for a leak
        for start in (
            "sk-",
            "sk_" + "live_",
            "ghp" + "_",
            "glpat" + "-",
            "xoxb" + "-",
            "hf" + "_",
            "npm" + "_",
            "AIza",
            "password: ",
            "密碼：",
            "金鑰=",
            "DB_PASSWORD=",
            "DB_PASS=",
            "dbPassword: ",
            "clientSecret=",
            "TOKEN=",
            "GITHUB_TOKEN=",
            "AWS_SECRET_ACCESS_KEY=",
            'API_TOKEN="',
            "Authorization: Bearer ",
            "The password is ",
            "密碼是 ",
        ):
            with self.assertRaises(collab.Refused, msg=start):
                collab.guard(f"note\n{start}{body}\nend")
        for whole in (
            "AKIA" + "IOSFODNN7EXAMPLE",
            "eyJ" + "hbGciOiJI" + ".eyJ" + "zdWIiOiIxMjM0",
            "-----BEGIN " + "PRIVATE KEY-----",
            "postgres://amy:" + "Hunter2@db.example.com",
            'secret = "' + 'only-letters-here"',
            "password: Summer" + "2024$",
        ):
            with self.assertRaises(collab.Refused, msg=whole):
                collab.guard(whole)
        for plain in (
            "The password must be at least 8 characters.",
            "password: ********",
            "忘記密碼：請洽櫃台人員協助辦理",
            "密碼：至少 8 個字",
            "Secret: how it grew",
            "Password: required",
            "He kept the secret: everything was gone.",
            "sk-learn/ensemble/forest_classifier.py",
            "the flag bearer responsibilities are shared",
            'password = os.environ["DB_PASSWORD"]',
            "password: ${DB_PASSWORD_1}",
            "PWD=/home/user1/project2",
            "Access token: https://example.com/v2",
            'export API_KEY="your-' + 'api-key-1"',
            "password = get_password(user1)",
            "(password: optional)[1]",
            "password: sk-...",
            "max_token=190000",
            "MAX_TOKENS: 64000, about 2 bytes each",
            "TOKEN=${{ secrets.GITHUB_TOKEN }}",
            "next_token = tokenizer.read_token(line2)",
            "clientSecret: process.env.CLIENT_SECRET",
            "COMPASS=north-by-2-degrees",
            "The token: a 24-sided coin from 1897",
        ):
            collab.guard(plain)
        start = time.perf_counter()
        for slow in (
            "password" + " " * 50_000,
            "password: " + "a" * 50_000,
            "password:" * 6_000,
            "pwd:1" * 10_000,
            "password:「" * 5_000,
            "://a:" * 10_000,
            "eyJ-" * 12_000,
            "token=" * 8_000,
            "TOKEN=" + "a" * 50_000,
            "token=" + "-" * 50_000,
        ):
            with contextlib.suppress(collab.Refused):  # sent or not, none of these may keep the user waiting
                collab.guard(slow)
        self.assertLess(time.perf_counter() - start, 5)

    def test_records_are_ignored_even_where_someone_elses_gitignore_says_otherwise(self):
        Path(".collab").mkdir()
        Path(".collab/.gitignore").write_text("!*\n", encoding="utf-8")
        self.run_it("ask", "q.md", "--to", "codex")
        os.environ["FAKE_REPLY"] = GOOD
        self.review(to="codex")
        self.assertEqual(Path(".collab/.gitignore").read_text(encoding="utf-8"), "!*\n")  # not ours to change
        if os.name == "posix":  # a link left in the folder must not lead our writing elsewhere
            link = next(Path(".collab/reviews").iterdir()) / ".gitignore"
            link.unlink()
            link.symlink_to(Path("work.md").resolve())
            Path("task.md").write_text("another task", encoding="utf-8")
            self.review(to="codex")
            self.assertEqual(Path("work.md").read_text(encoding="utf-8"), "work NEWTEXT")
            link.unlink()
            link.write_text("*\n", encoding="utf-8")
        for record in [p for p in Path(".collab").rglob("*") if p.is_file() and p.name != ".gitignore"]:
            self.assertEqual(record.with_name(".gitignore").read_text(encoding="utf-8"), "*\n", record)

    def test_files_waiting_in_the_current_folder_are_never_run(self):
        for name in (
            "subprocess",
            "signal",
            "json",
        ):  # the watchdog is a Python of its own, and it must not look for its modules here
            Path(f"{name}.py").write_text("open('planted', 'w').close()", encoding="utf-8")
        self.assertEqual(self.run_it("ask", "q.md", "--to", "codex")[0], 0)
        self.assertFalse(Path("planted").exists())
        if os.name == "posix":
            shutil.copy2(shutil.which("claude"), "claude")
            os.environ["PATH"] = f".{os.pathsep}{os.environ['PATH']}"
        else:  # Windows looks here before PATH, and before its own folder
            Path("claude.cmd").write_text("@exit /b 0\n", encoding="utf-8")
            shutil.copy(Path(os.environ["SystemRoot"], "System32", "whoami.exe"), "tasklist.exe")
            self.assertTrue(collab.alive(os.getpid()))
        for argv in (["check"], ["ask", "q.md", "--to", "claude"]):
            with self.assertRaisesRegex(collab.Refused, "this folder has its own"):
                self.run_it(*argv)
        os.environ["PATH"] = (
            os.getcwd() + os.pathsep + os.environ["PATH"].split(os.pathsep, 1)[1]
        )  # the same folder, spelled out
        with self.assertRaisesRegex(collab.Refused, "this folder has its own"):
            self.run_it("check")

    def test_only_the_records_folder_is_added_and_nothing_else_changes(self):
        Path("sub").mkdir()
        Path("sub/keep.txt").write_text("mine", encoding="utf-8")
        Path(".agents").mkdir()  # the user's own, which must not be mixed up with the one made for Antigravity
        Path(".agents/hooks.json").write_text("{}", encoding="utf-8")
        before = {str(p): p.read_bytes() for p in Path(".").rglob("*") if p.is_file()}
        self.run_it("ask", "q.md", "--to", ALL)
        os.environ["FAKE_REPLY"] = GOOD
        self.review()
        os.environ["FAKE_FAIL"] = "codex"
        self.review("--deep")
        self.assertEqual(
            {str(p): p.read_bytes() for p in Path(".").rglob("*") if p.is_file() and p.parts[0] != ".collab"}, before
        )

    def test_secrets_empty_and_oversize_are_not_sent(self):
        for text in ("api_key = abcdefgh12345678", "ghp_" + "a" * 30, "  ", "字" * (collab.LIMIT // 3 + 1)):
            Path("q.md").write_text(text, encoding="utf-8")
            with self.assertRaises(collab.Refused):
                self.run_it("ask", "q.md", "--to", ALL)
        self.assertEqual(self.sent(), [])
        self.assertLess(
            collab.LIMIT, 192_000
        )  # Antigravity drops the rest without a warning, so a reviewer would judge half the work

    def test_review_pass_fix_and_unreadable(self):
        os.environ["FAKE_REPLY"] = GOOD
        self.assertEqual(self.review()[0], 0)
        Path("work.md").write_text("second", encoding="utf-8")
        os.environ["FAKE_REPLY"] = BAD  # says pass but lists a must-fix item
        code, out = self.review()
        self.assertEqual(code, 1)
        self.assertIn("change it to 3", out)
        self.assertIn('"needs changes"', self.run_it("status", "--last", "1")[1])
        Path("work.md").write_text("third", encoding="utf-8")
        os.environ["FAKE_REPLY"] = "looks good"
        self.assertEqual(self.review()[0], 2)
        self.assertEqual(self.run_it("status", "--last", "1")[0], 2)  # and status does not call it completed
        os.environ["FAKE_REPLY"] = GOOD
        self.assertIn(
            "Round 3", self.review()[1]
        )  # the incomplete round does not count and can be sent again unchanged

    def test_a_reply_with_raw_line_breaks_still_counts(self):
        os.environ["FAKE_REPLY"] = GOOD.replace("all correct", "all\ncorrect")
        self.assertEqual(self.review()[0], 0)

    def test_another_reviewer_may_look_at_the_same_work(self):
        os.environ["FAKE_REPLY"] = GOOD
        self.review(to="codex")
        self.assertEqual(self.review(to="claude")[0], 0)
        self.assertEqual(self.review("--deep", to="claude")[0], 0)
        self.assertEqual(len(self.sent()), 3)

    def test_a_reply_that_decides_nothing_is_not_a_result(self):
        for n, reply in enumerate(
            (
                '{"reason": "x", "must_fix": []}',
                '{"reason": "x", "must_fix": [], "pass": false}',
                '{"reason": "x", "must_fix": "none", "pass": true}',
                '{"reason": "x", "pass": true}',
                '{"reason": "x", "pass": true, "must_fix": {}}',
                '{"reason": " ", "pass": true, "must_fix": []}',
                '{"reason": true, "pass": true, "must_fix": []}',
                '{"reason": "x", "pass": false, "must_fix": [null]}',
                '{"reason": "x", "pass": false, "must_fix": [{"problem": []}]}',
            )
        ):
            Path("work.md").write_text(f"version {n}", encoding="utf-8")
            os.environ["FAKE_REPLY"] = reply
            self.assertEqual(self.review(to="codex")[0], 2, reply)
        for answers, code in (
            ([None], 2),
            ([{}], 2),
            ([{"answer": "yes"}], 2),
            ([{"task": 1, "answer": "  ", "stuck": ""}], 2),
            ([{"task": 1, "answer": [], "stuck": False}], 2),
            ([{"task": 1, "answer": 42}], 0),
            ([{"task": 1, "answer": 0}, {"task": 2, "answer": ["a", "b"], "stuck": False}], 0),
        ):
            os.environ["FAKE_REPLY"] = json.dumps({"reason": "clear", "answers": answers, "must_fix": [], "pass": True})
            Path("work.md").write_text(str(answers), encoding="utf-8")
            got, out = self.review(to="codex", kind="reader")
            self.assertEqual(got, code, answers)
            self.assertNotIn("getting stuck", out)
        os.environ["FAKE_REPLY"] = json.dumps(
            {
                "reason": "clear",
                "answers": [{"task": 1, "answer": "yes", "stuck": "a little"}],
                "must_fix": [],
                "pass": True,
            }
        )
        self.assertIn("1 answers mention getting stuck", self.review("--deep", to="codex", kind="reader")[1])
        os.environ["FAKE_REPLY"] = json.dumps(
            {"reason": "clear", "answers": [{"task": 1, "stuck": "could not find it"}], "must_fix": [], "pass": True}
        )
        Path("work.md").write_text("no answer in here", encoding="utf-8")
        self.assertEqual(self.review(to="codex", kind="reader")[0], 2)  # not a pass while a task has no answer

    def test_every_source_is_sent_and_the_work_is_sent_as_it_is(self):
        os.environ["FAKE_REPLY"] = GOOD
        for name, text in (
            ("a.md", "first fact"),
            ("b.md", "second fact"),
            ("c.md", "third fact"),
            ("work.md", "    print(1)"),
        ):
            Path(name).write_text(text, encoding="utf-8")
        self.review("--source", "a.md", "b.md", "--source", "c.md", to="codex")
        for part in ("first fact", "second fact", "third fact", "<WORK>\n    print(1)"):
            self.assertIn(part, self.sent()[0]["text"])

    def test_similar_names_do_not_share_rounds(self):
        os.environ["FAKE_REPLY"] = GOOD
        for name in ("report A", "report_A"):
            self.assertIn(
                "Round 1,", self.run_it("review", name, "--to", "codex", "--task", "task.md", "--file", "work.md")[1]
            )

    def test_a_reply_cannot_overwrite_who_said_it(self):
        os.environ["FAKE_REPLY"] = json.dumps(
            {**json.loads(GOOD), "peer": "claude", "state": "failed", "fault": "x", "seconds": 999}
        )
        code, out = self.review(to="codex")
        self.assertEqual(code, 0)
        self.assertIn("passed by codex", out)
        self.assertNotIn("999", out)

    def test_empty_or_missing_material_is_not_sent(self):
        Path("empty.md").write_text(" \n", encoding="utf-8")
        for argv in (
            ["--task", "empty.md", "--file", "work.md"],
            ["--task", "task.md", "--file", "empty.md"],
            ["--task", "task.md", "--file", "work.md", "--source", "empty.md"],
            ["--task", "task.md", "--file", "work.md", "--kind", "overall"],
        ):
            with self.assertRaises(collab.Refused):
                self.run_it("review", "the report", "--to", "codex", *argv)
        self.assertEqual(self.sent(), [])

    def test_a_file_that_is_not_text_is_named(self):
        Path("report.docx").write_bytes(b"PK\x03\x04\x87\xa4")
        for argv in (
            ["ask", "report.docx", "--to", "codex"],
            [
                "review",
                "the report",
                "--to",
                "codex",
                "--task",
                "task.md",
                "--file",
                "work.md",
                "--source",
                "old.md",
                "report.docx",
            ],
        ):
            with self.assertRaisesRegex(collab.Refused, "report.docx is not UTF-8 text"):
                self.run_it(*argv)
        self.assertEqual(self.sent(), [])

    def test_two_reviews_at_once_keep_both_results(self):
        os.environ["FAKE_REPLY"] = GOOD
        self.review(to="codex")
        folder = next(Path(".collab/reviews").iterdir())
        saved, collab.send_all = (
            collab.send_all,
            lambda *a: (
                (folder / "r2.json").write_text((folder / "r1.json").read_text(encoding="utf-8"), encoding="utf-8")
                and saved(*a)
            ),
        )
        self.addCleanup(setattr, collab, "send_all", saved)
        self.review(to="claude")
        self.assertEqual(sorted(p.name for p in folder.glob("r[0-9]*.json")), ["r1.json", "r2.json", "r3.json"])
        busy = {"pid": os.getpid(), "until": time.time() + 60, "peers": {"codex": {"state": "running"}}}
        (folder / "progress-1.json").write_text(json.dumps(busy), encoding="utf-8")
        Path("work.md").write_text("another version", encoding="utf-8")
        with self.assertRaises(collab.Refused):  # the same name is still being reviewed
            self.review(to="codex")
        asleep = {
            "pid": os.getpid(),
            "until": 0,
            "peers": {"codex": {"state": "running", "pid": os.getpgrp() if os.name == "posix" else os.getpid()}},
        }
        (folder / "progress-1.json").write_text(json.dumps(asleep), encoding="utf-8")
        with self.assertRaises(collab.Refused):  # still going after the laptop slept past the deadline
            self.review(to="codex")
        (folder / "r3.json").write_text('{"call": 3,', encoding="utf-8")  # half a record does not block the others
        self.assertEqual(self.run_it("review", "the report", "--show")[1].count("Result: passed"), 2)

    def test_same_content_and_too_many_rounds_are_blocked(self):
        os.environ["FAKE_REPLY"] = BAD
        self.review()
        with self.assertRaises(collab.Refused):
            self.review()
        for n in range(2, 6):
            Path("work.md").write_text(f"version {n}", encoding="utf-8")
            out = self.review()[1]
        self.assertIn("Ask the user", out)
        Path("work.md").write_text("version 6", encoding="utf-8")
        with self.assertRaises(collab.Refused):
            self.review()
        self.assertEqual(self.review("--more")[0], 1)
        self.assertEqual(self.run_it("review", "the report", "--show")[1].count("Round 1,"), 1)

    def test_compare_maps_hidden_labels_back(self):
        os.environ["FAKE_REPLY"] = "PICK_NEW"
        code, out = self.review("--old", "old.md", kind="compare")
        self.assertEqual(code, 0)
        self.assertIn("new 3, old 0", out)
        self.assertIn("A was new and B was old", out)
        first = {"NEWTEXT" in x["text"].split("<A>")[1].split("<B>")[0] for x in self.sent()}
        self.assertEqual(first, {True, False})  # not everyone saw the same version first
        self.assertTrue(
            all("new" not in x["text"].split("<A>")[1] and "old" not in x["text"].split("<A>")[1] for x in self.sent())
        )
        with self.assertRaises(collab.Refused):
            self.review(kind="compare")

    def test_compare_survives_a_null_list_and_hides_file_names(self):
        os.environ["FAKE_REPLY"] = '{"reason": "close", "pick": "tie", "worse_at": null}'
        Path("old-facts.md").write_text("a fact", encoding="utf-8")
        code, out = self.review("--old", "old.md", "--source", "old-facts.md", kind="compare")
        self.assertEqual((code, "tie 3" in out), (1, True))
        self.assertNotIn("old-facts", self.sent()[0]["text"])
        self.assertIn("tie 3", self.run_it("review", "the report", "--show")[1])
        with self.assertRaises(collab.Refused):
            self.review("--old", "old.md", "--source", "old.md", kind="compare")
        with self.assertRaises(collab.Refused):
            self.review("--old", "work.md", kind="compare")
        Path("indented.md").write_text("    " + Path("work.md").read_text(encoding="utf-8"), encoding="utf-8")
        self.assertEqual(self.review("--old", "indented.md", kind="compare")[0], 1)  # a space at the start can matter

    def test_nothing_sent_has_its_own_exit_code_and_no_prompt(self):
        Path("empty.md").write_text("", encoding="utf-8")
        for argv in (
            ["ask", "empty.md"],
            ["ask", "missing.md"],
            ["ask", "q.md", "--to", "gpt"],
            ["ask"],
            ["review", "x"],
            ["nonsense"],
        ):
            p = subprocess.run(
                [sys.executable, str(SCRIPT), *argv],
                capture_output=True,
                text=True,
                stdin=subprocess.DEVNULL,
                timeout=20,
            )
            self.assertEqual((p.returncode, p.stdout), (4, ""), argv)
            self.assertIn("Not sent", p.stderr)
        self.assertEqual(self.sent(), [])

    def test_an_answer_that_cannot_be_saved_is_printed_not_lost(self):
        os.environ["FAKE_RM"] = os.path.abspath(".collab")
        code, out = self.run_it("ask", "q.md", "--to", "codex")
        self.assertEqual((code, json.loads(out)["reply"]), (0, "answer from codex"))

    def test_an_answer_survives_a_failed_cleanup_and_half_an_emoji(self):
        real = tempfile.TemporaryDirectory.cleanup

        def fails(folder):
            real(folder)
            raise OSError("Directory not empty")

        os.environ["FAKE_REPLY"] = "HALF_AN_EMOJI"
        with mock.patch.object(tempfile.TemporaryDirectory, "cleanup", fails):
            code, out = self.run_it("ask", "q.md", "--to", "claude")
            os.environ["FAKE_FAIL"] = "claude"
            failed = self.run_it("ask", "q.md", "--to", "claude")[1]
        self.assertEqual((code, Path(json.loads(out)["file"]).read_text(encoding="utf-8")), (0, "done ?\n"))
        self.assertIn("not logged in", failed)  # the reason that matters, not the folder that could not be deleted

    def test_a_crash_after_sending_is_not_exit_code_1_or_4(self):
        code = (
            f"import runpy, sys; sys.argv=['collab.py','ask','q.md','--to','codex']; import json; real=json.dumps; "
            f"json.dumps=lambda o,**k: 1/0 if isinstance(o,dict) and 'reply' not in o and o.get('state')=='completed' and 'file' in o and 'peer' in o else real(o,**k); runpy.run_path({str(SCRIPT)!r}, run_name='__main__')"
        )
        p = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=20)
        self.assertEqual((p.returncode, len(self.sent())), (2, 1), p.stderr)
        self.assertIn("Already sent", p.stderr)

    def test_a_peer_cannot_pass_the_question_on(self):
        self.run_it("ask", "q.md", "--to", "codex")
        self.assertIn(collab.NESTED, self.sent()[0]["env"])
        os.environ[collab.NESTED] = "1"
        with self.assertRaises(collab.Refused):
            self.run_it("ask", "q.md", "--to", "claude")
        self.assertEqual(len(self.sent()), 1)

    def test_status_says_when_older_calls_are_left_out(self):
        self.assertEqual(
            self.run_it("status")[0], 4
        )  # nothing was sent from this folder, which is not the same as all done
        self.run_it("ask", "q.md", "--to", "codex")
        self.run_it("ask", "q.md", "--to", "claude")
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code, out = self.run_it("status", "--last", "1")
        self.assertEqual((code, len(out.splitlines())), (0, 1))
        self.assertIn("last 1 of 2", err.getvalue())

    def test_one_vendor_is_never_called_a_cross_check(self):
        os.environ["FAKE_REPLY"] = GOOD
        self.assertIn("Only one vendor", self.review(to="claude,claude")[1])
        self.assertEqual(len(self.sent()), 1)


if __name__ == "__main__":
    unittest.main()
