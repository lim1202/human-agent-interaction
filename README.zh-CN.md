# Human–Agent Interaction · 人机协作

[English](README.md)

v0.1.0 是纯 Markdown 的 Agent Skill，用于证据化的软件交付。一个入口提供九项能力，支持单独调用和 Deliver 组合编排。[能力规范](skills/human-agent-interaction/references)集中维护。

## 安装与启动

在仓库根目录执行 [用户级符号链接安装步骤](README.md#install-in-local-codex)。安装前检查同名路径，保留已有文件、目录及链接。然后在另一个项目的新本机 Codex 会话用 `/skills` 或输入 `$` 选中 `human-agent-interaction`。

HAI 仅在显式调用时启用。

```text
$human-agent-interaction deliver
按 docs/feature.md 中已确认的需求实施。
```

Deliver 的 Coding 和 Review 均默认使用 Delegate，可单独指定任一字段覆盖默认值。

Skill 解读后缀。可用值为 `deliver`、`clarify`、`design`、`delegate`、`review`、`verify`、`explain`、`retro`、`handoff`。可单独输入 `$human-agent-interaction explain` 并附上要解释的内容。

Delegate 使用本机 Codex CLI 已配置的 profile。Review Delegate 调用 `open-code-review-delegate`，Review Native 调用 `open-code-review`。具体见 [Delegate](skills/human-agent-interaction/references/delegate.md) 和 [Review](skills/human-agent-interaction/references/review.md)。

## 最小人工验收

在其他项目的新会话确认能发现技能，用 Explain 解释一段随提示提供的技术材料，检查结论优先且证据缺口清晰。再用临时工作区和一项已确认的小任务调用 Deliver，Coding 与 Review 选 Inline，检查结果明确标注自审，提供实际验证证据和最小人工验收步骤。
