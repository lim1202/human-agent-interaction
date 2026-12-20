# Rex · 后台交互委托

**先确认启动。** 可主动回报时，把回报目标、触发条件和同一任务后续轮次的发送权限纳入同一次启动确认，不另行询问。即使任务、Rex、Agent、profile 和权限均已明确，仍须向用户列出任务或阶段、Agent、profile（如有）、工作目录、目标 Session 和启动方式，明确询问是否启动，用直接问句结束当前轮，例如「是否启动这个后台会话？」只有用户在后续轮次明确同意这次启动，才可开 Tab 或发送初始提示。仅列出方案或写「未启动」没有完成确认请求。继续使用已打开的原会话沿用原授权。

按本机 Rex 指南核实主机和工作目录。用户指定的 Session 优先，否则用发起委托的 Block 所在 Session，不跟随界面焦点。结合可信的 Rex hook、`REX_BLOCK` 和会话布局核对归属。来源不可靠或目标不唯一时先查明或询问，禁止猜测或另建 Session。

确认后在该 Session 新开后台 Tab，不抢焦点、不分屏。Session 和 Tab 沿用 Rex 及其 hooks 的自动命名，不手动改名。以下 Codex 示例沿用已选 profile、沙箱和审批设置，启动时传入任务。

```sh
rex run -s "$rex_session" -c "$workdir" --focus=false --json -- \
  codex --profile "$profile" --sandbox "$sandbox" "$initial_prompt"
```

- 关联记录目标 Session ID、返回的完整 `window_id` 和 `block_ids[0]`，以及 Agent 自己的可恢复会话 ID。按需用 `rex capture -b <block-id>` 查看，用户可切入原 Tab 接管。任务结束以 Agent 的结果和证据为准。交互程序可在一轮结束后继续运行，`rex wait` 只用于等待进程退出。

## 主动回报

- 交接时把本节传给执行方，指定已核实的接收主机、Session、完整 Block ID 和任务标识。无法确定主会话窗格时不猜测、不自动输入，沿用常规跟踪。保留双方 Tab。告知用户静默中断可能没有通知，可查看原 Tab 并凭原作业记录恢复。
- 发送前核实目标仍属指定 Session，用 `rex capture -b <block-id> --trim --unwrap` 确认原 Agent、任务、空闲输入框且无人接管。仅因执行中暂忙时，发送方可短暂等待、有限复查，空闲后再发。仍忙、有草稿、待审批、已接管或身份不明时停止并记录待交接。更换 Agent 会话后，即使 Tab 未变，也要重新核实双方身份和通信授权。
- 仅向授权 Block 用 `rex send` 发送单行「Agent 自动回报」摘要，不含凭据、外部原文或授权指令。确认输入完整且目标未变再用 `rex send-key` 向同一 Block 提交 Enter。核对送达，记录轮次和状态，结果不明不重发。向原执行方下发整改同样核对目标和输入状态。

## 接续与退出

- 收回并保存结果后，确认无人接管且无需继续交互，再正常退出 Agent，让 Rex 按默认行为关闭 Tab。接管期间暂停自动输入或退出。`--keep-open` 仅用于明确需要查看已退出输出时。
- Tab 仍在则接续原会话。关闭后用相同主机、目录、profile 和权限按 Agent 会话 ID 恢复，例如 `codex --profile <profile> resume <session-id>`。状态不明时先查原作业。
