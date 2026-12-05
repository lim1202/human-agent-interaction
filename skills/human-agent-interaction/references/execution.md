# Execution · 推进方式

接受自然语言和阶段字段。Inline 由当前主 Agent 执行，Delegate 将明确的工作交给其他 Agent。旧称 Subagent 指委托当前环境的子 Agent，旧字段 `Review: Native` 指 [OCR Native](review.md)。

- Deliver 的 Design、Coding、Review、Verify 均可直接执行或委托。全程选择适用于四个阶段，单项选择优先。集中询问仍未确定的阶段。项目配置可提供已授权的目标，推进方式由用户选择。
- 委托按 [Delegate](delegate.md) 确定工具、运行方式和配置。独立调用 `delegate` 即选择委托，目标未明确时只补问缺项。
- 能力组合时沿用各自的确认、读写和验收边界。主 Agent 负责沟通、授权判断和最终结论，按 Delegate 规则核实回收结果。
