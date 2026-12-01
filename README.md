# Human–Agent Interaction

[简体中文](README.zh-CN.md)

Human–Agent Interaction v0.1.0 is a Markdown-only Agent Skill for evidence-based software delivery. One entry point provides nine capabilities that can run independently or as part of Deliver. The workflow rules are maintained in the [skill references](skills/human-agent-interaction/references).

## Install in local Codex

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

In a fresh local Codex session in another project, use `/skills` or type `$` to select `human-agent-interaction`. See the [Codex skills guide](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) and the [Agent Skills specification](https://agentskills.io/specification).

## Use

Invoke the skill explicitly with `$human-agent-interaction`.

```text
$human-agent-interaction deliver
Implement the confirmed requirements in docs/feature.md.
```

Deliver defaults both Coding and Review to Delegate. Specify either field to override its default.

The word after the skill mention selects a capability. Available selectors are `deliver`, `clarify`, `design`, `delegate`, `review`, `verify`, `explain`, `retro`, and `handoff`.

Delegate uses locally configured Codex CLI profiles. Review Delegate uses `open-code-review-delegate`; Review Native uses `open-code-review`. See [Delegate](skills/human-agent-interaction/references/delegate.md) and [Review](skills/human-agent-interaction/references/review.md).

For a read-only acceptance check in a fresh session, try `$human-agent-interaction explain` with a small supplied technical example. A useful response gives the conclusion first and identifies evidence gaps. To exercise Deliver, use a disposable workspace and a small confirmed task with both modes set to Inline. Check that the report identifies the review as self-review, cites actual verification and gives a minimal manual acceptance check.
