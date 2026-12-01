# Deliver · 自主交付

输入是已明确的任务、范围、验收标准及启动模式。Coding 支持 Delegate、Subagent、Inline。Review 支持 Delegate、Subagent、Inline、Native。Coding 和 Review 各自默认使用 Delegate。任一字段省略时，仅对该字段应用默认值。用户明确指定的合法值优先。显式给出的模式非法或有歧义时，先确认再执行。默认模式也须遵守项目与环境的授权约束，所需能力不可用时上报阻塞。模型、配置、执行模式及独立性要求在执行中保持用户选择。

主 Agent 始终负责设计、任务统筹、整合、核实评审以及最终验证。先恢复项目记录，核对项目 Harness、代码、文档与 Git 状态。若重大需求不明确，读取 [Clarify](clarify.md) 并先澄清。启动授权覆盖已明确范围内的设计、实现、修复和验证。独立 Design 的确认门在此组合调用中豁免。重大需求变化、关键决策和额外授权仍由用户处理。

`Design → [[Coding → Review] × n → Verify] × n → Explain → 人工确认`

| 阶段 | 先读取 | 行动与退出条件 |
| --- | --- | --- |
| Design | [Design](design.md) | 主 Agent 明确实施计划和验收标准，完成必要的可行性检查 |
| Coding | Delegate 时读 [Delegate](delegate.md) | 按选定模式实现。Inline 由主 Agent 直接执行。Subagent 使用当前环境子 Agent，提供任务规范和验收标准，隔离并行写入。主 Agent 核实并整合实际改动 |
| Review | [Review](review.md)，Delegate 时再读 [Delegate](delegate.md) | 按选定模式评审实际候选版本。需要修复时回到 Coding，修复后的变更重新评审 |
| Verify | [Verify](verify.md) | 主 Agent 按验收标准实测。失败时定位根因，回到 Coding 或 Design，再重新评审与验证 |
| Explain | [Explain](explain.md) 与 [Presentation](presentation.md) | 按证据汇报最终状态、关键变化、评审验证结果、遗留风险和最小人工验收 |

在进入各阶段前显式读取其规范。重入时核对此前所读版本与当前任务状态，规范变更或上下文丢失时重读。任何新会话和子 Agent 都须收到适用规范与任务上下文，详见 [Delegate](delegate.md)。阶段问题由主 Agent 归因并返回适当阶段修正。评审或验证的覆盖、证据或独立性不足时保留相应状态。

沿用项目记录保存关键决策、进展和验证结果。内部协调和可恢复异常自主处理。仅在重大变化、关键取舍、额外授权、真实阻塞或持续返工无实质进展时上报。以进展和证据决定是否继续循环，无固定轮次。受阻时仍可按 Explain 汇报当前状态和缺失条件。

整个交付闭环完成后，按既有授权与项目 Git 规范处理提交和普通推送，核查目标、范围及推送副作用。部署、发布、破坏性操作及会触发部署的普通推送需要相应授权。最终报告必须单列最小人工验收，即使改动很小也要给出一个可执行的操作、预期结果和关注点。说明自动验证结论及人工验收是否仍待确认。
