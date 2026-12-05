# Execution · 推进方式

Deliver 的 Design、Coding、Review、Verify 各自接受以下三种写法，也接受等价的自然语言安排。

| 写法 | 执行方式 |
| --- | --- |
| `Inline` | 由当前主 Agent 执行 |
| `Subagent` | 使用当前环境的子 Agent。按委托规则交接与回收，已指定执行目标 |
| `Delegate` | 委托给指定目标，例如使用某个 CLI profile 启动独立后台会话。按 [Delegate](delegate.md) 补齐工具、运行方式与必要配置 |

- 全程选择适用于四个阶段，单项选择优先。集中询问未确定的阶段和委托目标。项目配置可提供已授权的目标，推进方式由用户选择。
- 所选子 Agent 或委托目标不可用，或无法满足所需独立性时，说明对应阶段的限制，等用户选择可行安排。独立调用 `delegate` 即选择委托。既有字段 `Review: Native` 仍指 [OCR Native](review.md)。
- 能力组合时沿用各自的确认、读写和验收边界。主 Agent 负责沟通、授权判断和最终结论，按 Delegate 规则核实回收结果。
