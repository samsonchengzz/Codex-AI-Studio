---
name: software-project-launcher
description: Turn a product idea into a scoped release, create a project with role-specific agents and hand off to its lead. Use for discovery, team setup or project resumption. 用于软件需求访谈、项目创建、组队和交接。
---

# Software Project Launcher

Use the user's language. In a dedicated chat perform the assigned role directly. Otherwise start with the [launch lead](references/software-project-lead.md). Distinguish a request for advice from a request to create files or start long-lived chats.

1. Turn existing answers into a brief. Ask one unanswered question at a time with clickable choices when available. Clarify the audience, the first successful task, acceptance criteria and features to defer.
2. Check for an existing project before creating a new one. Recommend a technical approach, a minimal team and a first milestone. Preserve existing decisions when resuming.
3. Follow the [desktop and CLI guide](references/desktop-launch.md). Pass `--lang en` for English project records and prompts, or `--lang zh` for Chinese. Preview file changes, then apply the requested changes. A request for dedicated chats requires actual desktop tools or manual setup. Respect the user's scope for creating or messaging chats.
4. Hand off the agreed scope and next step. For UI products, review the clickable prototype before starting the approved implementation. Verify the main path with independent tests and keep the results separate from simulated examples.

## 中文说明

从安装工作区读取本 Skill。按用户使用的语言沟通，英文文档用 `--lang en`，中文用 `--lang zh`。先区分咨询、单项任务、新建和接续。在岗位专用聊天里直接履行该岗职责，无需再派同名 Agent。未指定岗位时按软件项目总负责人的指南组织工作。

## 按任务选择指南

| 岗位 | 交付 |
| --- | --- |
| [软件项目总负责人](references/software-project-lead.md) | 立项说明、优先级、里程碑和交接 |
| [软件产品经理](references/software-product-manager.md) | 用户场景、首版范围、页面行为和验收例子 |
| [软件技术架构师](references/software-architect.md) | 技术选择、模块边界、成本和验证办法 |
| [软件团队搭建员](references/software-team-builder.md) | 开发岗位、文件分工和团队配置 |

核心流程只需本 Skill 自带脚本与 Python 标准库。用户已有额外工作流时可参阅[可选框架](references/frameworks.md)。

## 从想法到首版

1. **复述想法。** 提取实际用户、触发场景、想得到的结果、首版范围以及一次能观察的成功。一次只问一个影响决策的问题，优先展示可点击选项，收到答案后再继续。技术事实自行核查，不重复询问已明确的决定。
2. **给出首版计划。** 包含先做与暂缓的功能、验收路径、技术建议、岗位和待定项。先查目标项目是否存在。仅咨询时交付建议，已存在时按该项目规则、最新进度和实际文件接续。
3. **按委托立项。** 遵循[本地生成及可选桌面流程](references/desktop-launch.md)。生成项目和创建聊天分别判断授权。用户明确要求新建专用聊天时才执行聊天操作。宿主缺少所需能力时提供手动初始化提示词，报告仍待核验的步骤。
4. **先评审再实现。** 界面产品先交页面行为和可交互预览，标记样例数据和模拟内容。用户认可并同意制作后再开始正式开发。无界面产品先给输入输出样例。按已批准的范围直接接续。
5. **实现并验证。** 先打通一个真实场景，按输入版本、文件范围与接口分派任务。由测试岗从实际入口独立验证，复测修复项。无独立验证时标为自测，说明未覆盖的范围。
6. **交接。** 项目内的 PROJECT.md 记录目标和验收路径，ROADMAP.md 记录里程碑，STATE.md 记录进度与接手人，DECISIONS.md 记录关键决定。团队资料放在目标项目的 team/。报告实际可用的入口、已确认的岗位、首个里程碑和待办。

创建岗位文件不会创建聊天、发送消息、部署应用或对外发布。仅在用户明确委托相关操作且宿主支持时执行，已明确的委托不重复确认。
