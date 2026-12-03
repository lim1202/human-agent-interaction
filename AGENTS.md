# 维护约定

- 能力和文档使用 Markdown。Codex 调用策略放在 Skill 的 `agents/openai.yaml`。能力规范以 `skills/human-agent-interaction/references/` 为准，入口维护路由，README 维护安装和调用示例。
- 修改前查看 Git 状态，保留已有改动。修改能力后最少核对 frontmatter、命名、链接、单独及组合调用、模式边界和授权。涉及多阶段工作时复用已有项目记录，有需要再记录关键决策和验证证据。
- 仓库维护验证使用 `python3 scripts/check_skill.py` 和 `python3 -B scripts/run_acceptance.py`。改动涉及触发、Deliver 启动或委托恢复时，条件允许则加跑对应的 `--live --scenario`，并记录未覆盖的宿主。
- 提交前检查完整变更、暂存范围和 `git diff --check`。按现有授权进行原子提交与普通推送。验证失败、变更无法隔离或目标不明确时报告阻塞。
- 发布、部署、触发部署的推送、强推和远端历史重写需明确授权。日志、密钥和本机 profile 配置留在仓库外。
