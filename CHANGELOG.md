# Changelog

## Unreleased

- Refine two-way Rex handoffs, fresh-session recovery, independent retesting and stage completion.
- Resume delegated stages from authorized completion or blocker reports without polling Rex tabs.
- Group delegated tabs in the initiating Rex session by default and track terminal and agent IDs separately.
- Ask for confirmation before opening a new interactive Rex delegation.
- Make delegated activity traceable and clarify authorization for pushes that trigger deployment.
- Select interactive Codex delegation in verified Rex sessions, preserve explicit modes, and load Rex guidance on demand.
- License the repository under MIT and bundle the license with the installable skill.
- Document npx skills installation, version pinning, and skill discovery in both README files.
- Document Inline, Subagent, and Delegate as per-stage choices for Deliver.
- Load execution guidance when needed, trim repeated delivery rules, and scope delegated result checks to the required coverage and evidence.
- Show concise delegated task status in temporary terminals, keep full logs, and follow the runner’s default exit behavior.
- Apply concise, plain-language communication throughout the workflow, including progress, decisions, and delegated results.
- Explain design tradeoffs before implementation, review avoidable complexity, and make verification reports actionable.

- Add offline checks and opt-in Codex smoke tests for skill triggering, Deliver startup, and delegation recovery with a mock executor.
- Configure on-demand skill invocation in Codex, Claude Code, VS Code Copilot, and OpenCode.
- Clarify safe recovery for uncertain delegated jobs and minimum evidence for independent reviews; add a bilingual cross-host smoke-test procedure.

- Ask how to proceed when Deliver is invoked without an execution preference.
- Let all task capabilities compose with tool-agnostic delegation and accept natural-language execution choices.
- Let users choose direct execution or a delegation target for each Deliver stage, including Design and Verify.

## 0.1.0

- Added the `human-agent-interaction` entry point and nine standalone capabilities.
- Added Deliver orchestration with explicit phase reference loading, execution modes, evidence gates, and a human acceptance check.
- Added shared guidance for visual communication and progressive disclosure, plus bilingual local installation and usage notes.
