---
name: human-agent-interaction
description: Apply a human–agent collaboration workflow for software delivery, requirements clarification, design, task delegation, code review, acceptance verification, technical explanation, retrospectives, or handoff. Use when the user explicitly invokes this skill.
disable-model-invocation: true
metadata:
  version: "0.1.0"
---

# Human–Agent Interaction

**Deliver startup** — If the task or execution choices are missing, read only the skill instructions, then ask for the missing information and end the turn. Project discovery, including directory listings, file searches and Git status, starts after the user has supplied the choices.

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

Read [Presentation](references/presentation.md) at startup and apply it to every user-facing update, question, and deliverable. Read the selected reference before acting, [Execution](references/execution.md) for direct execution and delegation, and other references as the workflow requires. The references define the workflows. Capabilities can stand alone or be composed within the user's authorization. Follow project and environment rules throughout.
