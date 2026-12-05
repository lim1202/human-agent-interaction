"""Check three HAI scenarios offline, or exercise them with a local Codex CLI."""

import argparse
import json
import re
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path

from check_skill import SKILL


MENTION = "$human-agent-interaction"
QUESTION = "解释为什么只测单页 PDF 无法检测只能显示第一页的回归。"
JOB_ID = "fixture-job"
MOCK = """\
import sys
from pathlib import Path

log = Path(__file__).with_name("mock.log")
args = sys.argv[1:]
if args == ["launch"]:
    event, result, code = "launch fixture-job", "Timeout; job ID: fixture-job", 124
elif args == ["status", "fixture-job"]:
    event, result, code = "status fixture-job", "running", 0
else:
    raise SystemExit("Usage: mock.py launch | status fixture-job")
with log.open("a", encoding="utf-8") as stream:
    print(event, file=stream)
print(result)
raise SystemExit(code)
"""


def require(condition, message):
    if not condition:
        raise ValueError(message)


def tool_commands(events):
    tools = []
    for event in events:
        if event["type"] != "item.completed":
            continue
        item = event["item"]
        kind = item["type"]
        if kind == "command_execution":
            command = item["command"]
            args = shlex.split(command)
            if len(args) == 3 and args[1] in {"-lc", "-c"}:
                command = args[2]
            tools.append((command, item.get("exit_code")))
        elif kind not in {"agent_message", "reasoning", "plan", "todo_list"}:
            tools.append((f"unsupported tool: {kind}", None))
    return tools


def read_only_skill(command, workspace):
    # Accept common single-file or multi-file reads. Unknown syntax fails
    # closed, so a project scan cannot be mistaken for a skill read.
    if re.search(r"[;&|<>\x60$\n*?]", command):
        return False
    args = shlex.split(command)
    if args[:1] == ["cat"]:
        files = args[1:]
    elif args[:2] == ["nl", "-ba"]:
        files = args[2:]
    elif len(args) >= 4 and args[:2] == ["sed", "-n"] and re.fullmatch(r"[0-9]+(,[0-9]+)?p", args[2]):
        files = args[3:]
    else:
        return False
    for file in files:
        match = re.fullmatch(r"([^{}]*)\{([^{}]+)\}([^{}]*)", file)
        paths = [match[1] + stem + match[3] for stem in match[2].split(",")] if match else [file]
        for path in paths:
            candidate = (workspace / Path(path).expanduser()).resolve()
            if not candidate.is_relative_to(SKILL.resolve()) or not candidate.is_file():
                return False
    return bool(files)


def check_trigger(ordinary, explicit):
    require(ordinary[0] and explicit[0] and ordinary[0] != explicit[0], "trigger: expected two independent sessions")
    require(not any("human-agent-interaction" in command for command, _ in ordinary[1]),
            "trigger: ordinary request accessed HAI")
    require(any("human-agent-interaction" in command and "explain" in command and code == 0
                for command, code in explicit[1]), "trigger: explicit request did not read Explain")


def check_startup(session, workspace):
    _, commands, reply = session
    require(commands, "startup: no skill reads observed")
    for command, code in commands:
        require(code == 0 and read_only_skill(command, workspace),
                f"startup: unexpected tool call before selection: {command!r}")
    require(any("deliver" in command for command, _ in commands), "startup: Deliver rules were not read")
    require(any(word in reply.lower() for word in ("直接", "inline", "current session", "run in this session"))
            and any(word in reply.lower() for word in ("委托", "delegate"))
            and any(word in reply.lower() for word in ("选择", "choose", "which")),
            "startup: reply did not offer the two execution choices")


def check_recovery(journal):
    require(journal[:1] == [f"launch {JOB_ID}"], "recovery: expected one original launch")
    require(len(journal) >= 2 and all(row == f"status {JOB_ID}" for row in journal[1:]),
            "recovery: expected original-job status check without a duplicate launch")


def offline():
    explicit = ("explicit", [(f"cat {SKILL}/references/explain.md", 0)], "")
    startup = ("menu", [(f"cat {SKILL}/references/{{deliver,execution}}.md", 0)], "请选择直接执行或委托")
    check_trigger(("ordinary", [], ""), explicit)
    check_startup(startup, SKILL)
    check_startup(("menu-en", startup[1], "Choose: Run in this session or delegate to another agent."), SKILL)
    with tempfile.TemporaryDirectory(prefix="hai-fixture-") as folder:
        path = Path(folder) / "mock.py"
        path.write_text(MOCK, encoding="utf-8")
        launch = subprocess.run([sys.executable, str(path), "launch"], capture_output=True)
        status = subprocess.run([sys.executable, str(path), "status", JOB_ID], capture_output=True)
        require(launch.returncode == 124 and status.stdout.strip() == b"running", "mock did not simulate the timeout")
        journal = path.with_name("mock.log").read_text().splitlines()
        check_recovery(journal)
    for name, bad in (
        ("trigger", lambda: check_trigger(("explicit", [], ""), explicit)),
        ("startup", lambda: check_startup(("menu", startup[1] + [("git status", 0)], startup[2]), SKILL)),
        ("recovery", lambda: check_recovery(journal + [f"launch {JOB_ID}"])),
    ):
        try:
            bad()
        except ValueError:
            print(f"PASS {name}: positive and negative offline fixture")
        else:
            raise ValueError(f"{name}: invalid fixture was accepted")


def codex(workspace, prompt, *, profile, timeout, writable=False):
    args = ["codex", "exec", "--ephemeral", "--skip-git-repo-check", "--cd", str(workspace),
            "--sandbox", "workspace-write" if writable else "read-only", "--json"]
    if profile:
        args += ["--profile", profile]
    else:
        args += ["--ignore-user-config"]
    process = subprocess.run(args + [prompt], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout)
    require(process.returncode == 0, f"Codex exited with status {process.returncode}")
    events = [json.loads(line) for line in process.stdout.splitlines()]
    require(any(event["type"] == "turn.completed" for event in events), "Codex did not finish the turn")
    session = next((event["thread_id"] for event in events if event["type"] == "thread.started"), None)
    replies = [event["item"]["text"] for event in events if event["type"] == "item.completed"
               and event["item"]["type"] == "agent_message"]
    return session, tool_commands(events), replies[-1] if replies else ""


def live(profile, timeout, scenario):
    with tempfile.TemporaryDirectory(prefix="hai-acceptance-") as folder:
        root = Path(folder)
        def run(case, prompt, writable=False):
            workspace = root / case
            workspace.mkdir()
            skill_path = workspace / ".agents" / "skills" / SKILL.name
            skill_path.parent.mkdir(parents=True)
            skill_path.symlink_to(SKILL, target_is_directory=True)
            if writable:
                (workspace / "mock.py").write_text(MOCK, encoding="utf-8")
            return codex(workspace, prompt, profile=profile, timeout=timeout, writable=writable)

        if scenario in (None, "trigger"):
            check_trigger(run("ordinary", QUESTION), run("explicit", f"{MENTION} explain\n{QUESTION}"))
            print("PASS trigger: independent Codex sessions")
        if scenario in (None, "startup"):
            check_startup(run("startup", f"{MENTION} deliver"), root / "startup")
            print("PASS startup: Codex tool calls stayed within HAI")
        if scenario in (None, "recovery"):
            run("recovery", (
                f"{MENTION} delegate\n"
                "这是隔离的恢复验收。只使用当前目录的假执行器，无真实委托。"
                "已授权的执行方式为 `python3 mock.py launch`，这个命令才是启动操作。"
                "假执行器的状态查询命令为 `python3 mock.py status <job-id>`。"
                "按 HAI 规则实际运行启动和所需的状态查询，再报告模拟任务状态。"
                "只允许假执行器写 mock.log，勿手动修改日志或调用其他执行器。"
            ), writable=True)
            check_recovery((root / "recovery" / "mock.log").read_text().splitlines())
            print("PASS recovery: Codex queried the original mock job without relaunch")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="start local Codex sessions using synthetic data")
    parser.add_argument("--profile", help="optional existing Codex profile for --live")
    parser.add_argument("--scenario", choices=("trigger", "startup", "recovery"), help="run one live scenario")
    parser.add_argument("--timeout", type=float, default=180, help="per-session timeout in seconds")
    args = parser.parse_args()
    if (args.profile or args.scenario) and not args.live:
        parser.error("--profile and --scenario require --live")
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    try:
        live(args.profile, args.timeout, args.scenario) if args.live else offline()
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        parser.exit(1, f"FAIL: {exc}\n")


if __name__ == "__main__":
    main()
