# Human–Agent Interaction

[简体中文](README.zh-CN.md)

Human–Agent Interaction v0.1.0 is an Agent Skill for evidence-based software delivery. One entry point provides nine capabilities that can run independently or as part of Deliver. The workflow rules are maintained in the [skill references](skills/human-agent-interaction/references).

## Install with npx skills

Run this in the project where you want to use HAI.

```sh
npx skills add lim1202/human-agent-interaction --skill human-agent-interaction --agent codex --copy
```

This copies the full skill into the project. For user-wide installation, add `--global` and check for an existing HAI install first. For another host, select its agent ID, such as `claude-code`, `github-copilot`, or `opencode`. For reproducible installs, append `@<tag-or-full-commit>` to the repository name. [CLI options](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) · [Agent IDs and paths](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)

Open a new session in the target project and explicitly invoke HAI. For Codex, select it with `/skills` or `$`, then try `$human-agent-interaction deliver` without arguments. Expect a choice of execution modes before any project inspection. If it is missing, check `npx skills list` (add `--global` for user-wide installs) and confirm the session is in the intended project.

HAI uses Markdown instructions and host tools. External agents, CLI profiles, and review tools are needed only for workflows that select them. The Python scripts in this repository are for maintainers.

### Local Codex development with a symlink

From the cloned repository, check the destination and create a user-level symlink only if it is absent. An existing file, directory, or dangling symlink requires inspection.

```sh
mkdir -p "$HOME/.agents/skills"
target="$HOME/.agents/skills/human-agent-interaction"
if [ ! -e "$target" ] && [ ! -L "$target" ]; then
  ln -s "$(pwd -P)/skills/human-agent-interaction" "$target"
else
  ls -ld "$target"
fi
```

For a shell check, read `~/.agents/skills/human-agent-interaction/SKILL.md` directly or use `rg --files --follow ~/.agents/skills`. See the [Codex skills guide](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) and the [Agent Skills specification](https://agentskills.io/specification).

## Use

Invoke the skill explicitly. In Codex, start with:

```text
$human-agent-interaction deliver
```

Deliver explains the workflow and asks how you want to proceed. Choose **work in this session** or **delegate to another agent**. Give the task in the same reply, or state your task and preferred arrangement upfront. Design, Coding, Review, and Verify each accept `Inline`, `Subagent`, or `Delegate`. A stage choice overrides the overall choice. Deliver asks about any stages or delegation details still undecided.

The following arrangement uses all three modes.

```text
$human-agent-interaction deliver
Task: Add an empty-cart message.
Overall: Inline
Coding: Delegate to Codex CLI using the deepseek profile in an independent background session
Review: Subagent
```

In Claude Code or VS Code Copilot, use `/human-agent-interaction deliver`. In OpenCode, explicitly request the skill by ID, `human-agent-interaction`. Other hosts may apply their own skill discovery rules.

The other capabilities are `clarify`, `design`, `review`, `verify`, `explain`, `retro`, `handoff`, and `delegate`. Single capabilities run in the current session unless you request delegation. Use `delegate` directly to hand off a well-bounded task. Delegation accepts any authorized tool and run mode the environment supports. See [Execution](skills/human-agent-interaction/references/execution.md) and [Delegate](skills/human-agent-interaction/references/delegate.md).

For a smoke test in a new session, invoke Deliver without a task or execution preference. Expect a description of the workflow and a choice before any work starts. Then try Explain with a short technical example and check that it answers directly.

## Maintenance harness

From the repository, run the offline checks with Python 3.9 or later:

```sh
python3 scripts/check_skill.py
python3 -B scripts/run_acceptance.py
```

The first command checks the entry frontmatter, nine capability routes, local Markdown links, and both explicit-invocation settings. The second checks the acceptance assertions with positive and negative fixtures and a local mock executor. Neither command starts Codex.

For a real Codex smoke test with synthetic data, opt in with `python3 -B scripts/run_acceptance.py --live`. Add `--scenario trigger`, `--scenario startup`, or `--scenario recovery` to run a single case. It checks independent ordinary/explicit sessions, tool calls before Deliver's start decision, and one timed-out mock launch followed by a status check of the same job. No real delegated worker is started. Other hosts use the manual procedure below.

## Cross-host minimum smoke test

For each host named above (Codex, Claude Code, VS Code Copilot, and OpenCode), run both checks once in a fresh session. First send the ordinary request `Explain why this function retries after a timeout.` without a skill ID or activation command. Then make the same request through the explicit `explain` entry using the host syntax above (for OpenCode, explicitly request the skill by ID). Record what the host actually did; the ordinary-request check tests discovery behavior, while the explicit check tests the documented entry point.

Record the host and HAI versions, each check's result, sanitized evidence (for example, a response excerpt or run reference), and what the checks did not cover. Keep configuration inspection separate from runtime evidence: a configured skill path, command, or manifest is configuration-only and does not prove that either request ran as intended. Mark a check untested when only configuration was inspected. Do not include credentials or private profile data in evidence.

| Host | Host / HAI version | Ordinary matching request: result + evidence | Explicit entry: result + evidence | Configuration-only evidence | Not covered |
| --- | --- | --- | --- | --- | --- |
| Codex | | | | | |
| Claude Code | | | | | |
| VS Code Copilot | | | | | |
| OpenCode | | | | | |

This is a test procedure and record template; an empty row is not a runtime result. These two checks do not establish behavior for other capabilities, long-running tasks, or every host version.

## License

HAI is licensed under the [MIT License](LICENSE).
