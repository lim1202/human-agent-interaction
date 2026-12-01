---
name: human-agent-interaction
description: Apply a human–agent collaboration workflow for software delivery, requirements clarification, design, task delegation, code review, acceptance verification, technical explanation, retrospectives, or handoff. Use when the user requests one of these workflows or explicitly invokes $human-agent-interaction.
metadata:
  version: "0.1.0"
---

# Human–Agent Interaction

Interpret the word after `$human-agent-interaction` as the capability below, case-insensitively. The remaining text contains the task, context, and any mode selections. In natural language or with no suffix, infer the capability only when intent is clear. Ask when ambiguity affects scope, side effects, or execution mode.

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

Read the selected reference before acting. Read related references when the selected capability calls for them, and read [Presentation](references/presentation.md) before preparing user-facing deliverables. The references define the workflows. Capabilities can stand alone or be composed within the user's authorization. Follow project and environment rules throughout.
