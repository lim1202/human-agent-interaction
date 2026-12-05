# Human–Agent Interaction · 人机协作

[English](README.md)

v0.1.0 是一个 Agent Skill，用于证据化的软件交付。一个入口提供九项能力，支持单独调用和 Deliver 组合编排。[能力规范](skills/human-agent-interaction/references)集中维护。

## 安装与启动

在仓库根目录执行 [用户级符号链接安装步骤](README.md#install-in-local-codex)。安装前检查同名路径，保留已有文件、目录及链接。然后在另一个项目的新本机 Codex 会话用 `/skills` 或输入 `$` 选中 `human-agent-interaction`。

在 Codex 中显式调用 HAI：

```text
$human-agent-interaction deliver
```

Deliver 会先说明交付流程，再请你选择**当前会话直接推进**或**委托其他 Agent**。可以一并回复任务，也可以在首条消息直接说明任务和安排。Design、Coding、Review、Verify 四个阶段都可分别填写 `Inline`、`Subagent` 或 `Delegate`，单项设置优先于全程设置。未确定的安排会集中询问。

下面的安排混用三种方式。

```text
$human-agent-interaction deliver
任务：为空购物车添加提示文案。
全程：Inline
Coding：Delegate，使用 Codex CLI 的 deepseek profile 启动独立后台会话
Review：Subagent
```

Claude Code 和 VS Code Copilot 使用 `/human-agent-interaction deliver`。OpenCode 可按 ID `human-agent-interaction` 显式加载。其他工具按各自的技能发现规则处理。

其他能力包括 `clarify`、`design`、`review`、`verify`、`explain`、`retro`、`handoff` 和 `delegate`。单项能力默认在当前会话执行，也接受自然语言委托。用 `delegate` 可直接交接任意边界明确的任务。委托目标由用户指定或选择，支持环境中可用且已授权的工具和运行方式。详见[推进方式](skills/human-agent-interaction/references/execution.md)和[任务委托](skills/human-agent-interaction/references/delegate.md)。

## 最小人工验收

在新会话只输入 `$human-agent-interaction deliver`，确认先介绍流程、给出两个选项并等待回复。再用 Explain 解释一段技术材料，确认直接回答。

## 维护验证

在仓库中用 Python 3.9 或更新版本运行离线检查：

```sh
python3 scripts/check_skill.py
python3 -B scripts/run_acceptance.py
```

第一条检查入口元数据、九个能力路由、本地 Markdown 链接和两套显式调用开关。第二条用正反样例和本地模拟执行器验证判定逻辑。两条命令都不启动 Codex。

用 `python3 -B scripts/run_acceptance.py --live` 可在临时目录用合成数据运行真实 Codex 冒烟。加 `--scenario trigger`、`--scenario startup` 或 `--scenario recovery` 可单独运行。它检查普通与显式请求是否走独立会话、Deliver 是否在确认前扫描工作区，以及模拟启动超时后是否只查询原任务而未重新启动。恢复场景只使用模拟执行器。其他宿主沿用下方人工验收。

## 跨宿主最小冒烟

对上文列出的每种宿主（Codex、Claude Code、VS Code Copilot、OpenCode），都在新会话各执行以下两项一次：先发送普通请求“解释这个函数为何会在超时后重试”，不附技能 ID 或调用命令；再用相同问题，按上文对应宿主的语法显式调用 `explain` 入口（OpenCode 则明确按 ID 请求该技能）。记录宿主的实际行为：普通请求检查技能发现行为，显式入口检查文档所述入口是否可用。

记录宿主及 HAI 版本、每项检查的结果、脱敏证据（例如响应摘录或运行引用）和未覆盖范围。配置检查与运行时证据分开记录：仅配置了技能路径、命令或清单，不能证明任一请求按预期运行；只检查配置时，将运行时检查标为未测试。证据中不要包含凭据或私有 profile 数据。

| 宿主 | 宿主 / HAI 版本 | 普通匹配请求：结果 + 证据 | 显式入口：结果 + 证据 | 仅配置层证据 | 未覆盖范围 |
| --- | --- | --- | --- | --- | --- |
| Codex | | | | | |
| Claude Code | | | | | |
| VS Code Copilot | | | | | |
| OpenCode | | | | | |

此处是测试步骤与记录模板；空白行不代表已获得运行时结果。这两项检查不覆盖其他能力、长时任务或所有宿主版本。
