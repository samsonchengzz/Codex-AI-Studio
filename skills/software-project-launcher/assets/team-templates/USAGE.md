# 选配项目岗位

新建完整项目走[建项目和实装团队](../../references/desktop-launch.md)。这里用于在已有项目增补岗位。在 macOS 或 Linux 上用 Python 3.9 或更高版本从本目录运行。指定已存在、由用户选定的项目目录。预览不写入，实际生成时追加 `--apply`。

```sh
python3 setup_team.py --project "/目标项目" --roles lead fullstack qa
python3 setup_team.py --project "/目标项目" --roles lead fullstack qa --apply
```

小型项目可用上面的三岗。需要前后端分工的界面项目可用 `lead ui frontend backend qa`。独立视觉资产按需增选 `art`，部署和回退演练按需增选 `ops`。角色分别为项目开发负责人、UI 设计师、前端、后端、全栈、独立测试、美术、运维，另外六种为 `product` 产品经理、`architect` 技术架构师、`database` 数据库工程师、`data` 数据工程师、`model` 模型工程师、`evaluation` AI 评测工程师。十四种岗位的完整职责见同目录 `roles.json`。

每个选定岗位生成 `.codex/agents/dev-<岗位>.toml` 和 `.agents/skills/dev-<岗位>/SKILL.md`。执行前逐项预检，同内容跳过，同名但内容不同或配置路径含链接时停止。中途遇到权限错误时查看新增记录，解决后可重跑。已有不同名称的同职责岗位先核对并沿用。

此工具只生成岗位文件。用户明确要求创建专用聊天时，先核对项目和岗位，再按授权创建、打开或复用。让聊天读取对应配置与基础 Skill，回报输入、职责和交付对象。记录真实聊天 ID 与初始化结果，随后用目标项目的实际入口验证交付。本脚本不会调整原有立项计划与聊天清单，后续增岗单独记入团队分工。发布与外部接入另按用户授权执行。
