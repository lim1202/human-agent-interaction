---
name: human-agent-interaction
description: Apply a human–agent collaboration workflow for software delivery, requirements clarification, design, task delegation, code review, acceptance verification, technical explanation, retrospectives, or handoff. Use when the user explicitly invokes this skill.
license: MIT
disable-model-invocation: true
metadata:
  version: "0.1.0"
---

# Human–Agent Interaction

**Deliver startup** — If the task or execution choices are missing, read [Deliver](references/deliver.md), [Execution](references/execution.md), and [Presentation](references/presentation.md) before asking for the missing information. If the execution choice is missing, ask the user to choose between running in the current session and delegating to another agent. End the turn after asking. Project discovery, including directory listings, file searches and Git status, starts after the user has supplied the choices.

**Rex startup** — For a new Rex background interactive delegation, selecting Rex, a profile, and a task does not approve launch. Before opening the tab or sending the task, present the plan and end the turn with an explicit question such as “是否启动这个后台会话？” Proceed only after an affirmative reply to that question in a later user turn. See [Rex delegation](references/delegate-rex.md).

After the user explicitly invokes this skill, interpret the first argument as the capability below, case-insensitively. The remaining text contains the task, context, and any preferences stated in natural language. In natural language or with no suffix, infer the capability only when intent is clear. Ask when ambiguity affects scope, side effects, or execution mode.

| Capability | Read |
| --- | --- |
| `deliver` | [Deliver](references/deliver.md) |
| `clarify` | [Clarify](references/clarify.md) |
| `design` | [Design](references/design.md) |
| `delegate` | [Delegate](references/delegate.md) |
| `review` | [Review](references/review.md) |
| `verify` | [Verify](references/verify.md) |
| `explain` | [Explain](references/explain.md) |
| `retro` | [Retro](references/retro.md) |
| `handoff` | [Handoff](references/handoff.md) |

Read [Presentation](references/presentation.md) at startup for all user-facing communication and read the selected reference before acting. Standalone capabilities run in the current session by default. The `delegate` capability explicitly selects delegation. Read [Execution](references/execution.md) for Deliver, delegation arrangements, or mixed modes. Follow project rules and the user's authorization.
