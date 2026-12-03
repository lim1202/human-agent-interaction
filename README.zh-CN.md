# Human–Agent Interaction · 人机协作

[English](README.md)

v0.1.0 是一个 Agent Skill，用于证据化的软件交付。一个入口提供九项能力，支持单独调用和 Deliver 组合编排。[能力规范](skills/human-agent-interaction/references)集中维护。

## 安装与启动

在仓库根目录执行 [用户级符号链接安装步骤](README.md#install-in-local-codex)。安装前检查同名路径，保留已有文件、目录及链接。然后在另一个项目的新本机 Codex 会话用 `/skills` 或输入 `$` 选中 `human-agent-interaction`。

在 Codex 中显式调用 HAI：

```text
$human-agent-interaction deliver
```

Deliver 会先说明交付流程，再请你选择**当前会话直接推进**或**委托其他 Agent**。可以一并回复任务，也可以在首条消息直接说明任务和安排。设计、实现、评审和验证都可单独指定直接执行或委托，并选择各自的工具与运行方式。未确定的安排会集中询问。

Claude Code 和 VS Code Copilot 使用 `/human-agent-interaction deliver`。OpenCode 可按 ID `human-agent-interaction` 显式加载。其他工具按各自的技能发现规则处理。

其他能力包括 `clarify`、`design`、`review`、`verify`、`explain`、`retro`、`handoff` 和 `delegate`。单项能力默认在当前会话执行，也接受自然语言委托。用 `delegate` 可直接交接任意边界明确的任务。委托目标由用户指定或选择，支持环境中可用且已授权的工具和运行方式。详见[推进方式](skills/human-agent-interaction/references/execution.md)和[任务委托](skills/human-agent-interaction/references/delegate.md)。

## 最小人工验收

在新会话只输入 `$human-agent-interaction deliver`，确认先介绍流程、给出两个选项并等待回复。再用 Explain 解释一段技术材料，确认直接回答。
