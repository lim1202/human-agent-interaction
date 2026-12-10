# Rex · 后台交互委托

按本机 Rex 指南确认会话、主机和工作目录，在不抢焦点的后台 Tab 启动交互式 Agent。以 Codex 为例，通过 CLI 的初始提示交接任务，使用已选 profile、沙箱和审批设置。

```sh
rex run -s "$rex_session" -c "$workdir" --label "$task" --focus=false --json -- \
  codex --profile "$profile" --sandbox "$sandbox" "$initial_prompt"
```

- 保存 Rex 返回的完整 `block_ids[0]` 和 Agent 自己的可恢复会话 ID。按需用 `rex capture -b <block-id>` 查看，用户可切入原 Tab 接管。任务结束以 Agent 的结果和证据为准。交互程序可在一轮结束后继续运行，`rex wait` 只用于等待进程退出。
- 收回并保存结果后，确认无人接管且无需继续交互，再正常退出 Agent，让 Rex 按默认行为关闭 Tab。接管期间暂停自动输入或退出。`--keep-open` 仅用于明确需要查看已退出输出时。
- Tab 仍在则接续原会话。关闭后用相同主机、目录、profile 和权限按 Agent 会话 ID 恢复，例如 `codex --profile <profile> resume <session-id>`。状态不明时先查原作业。
