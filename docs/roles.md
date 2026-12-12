# Choosing a team

[English walkthrough](#english-walkthrough) · [中文示例](#中文示例) · [PocketLedger example](../examples/first-project.md#english-walkthrough)

## English walkthrough

Start with the first result a user should be able to verify. Choose the smallest team that can deliver it and test it independently. The Studio workspace handles planning. Each product project keeps its own brief, decisions, team and progress.

### Four roles in the Studio workspace

| Role | Configuration | First deliverable |
| --- | --- | --- |
| Launch lead | [software-project-lead](../agents/software-project-lead.toml) | A shared understanding of the product and a plan for handing it off |
| Product manager | [software-product-manager](../agents/software-product-manager.toml) | A first-release scope with concrete acceptance criteria |
| Technical architect | [software-architect](../agents/software-architect.toml) | A proposed architecture, key trade-offs and a way to test feasibility |
| Team builder | [software-team-builder](../agents/software-team-builder.toml) | A roster that accounts for existing roles, missing capabilities and setup status |

### Fourteen roles available to a product project

Use the role IDs below with `launch.py --roles`. Include an implementation role and independent QA (`qa`). The launcher adds the project lead (`lead`) automatically. The project lead takes responsibility for this product after the Studio team hands it off.

| ID | Role | Example first deliverable |
| --- | --- | --- |
| `lead` | Project lead | Named owners, dependencies and the next milestone to review |
| `product` | Product manager | A prioritized release scope with acceptance criteria for each feature |
| `architect` | Software architect | Component boundaries and a diagram of the first data flow |
| `ui` | UI designer | A clickable preview of the main user journey |
| `art` | Visual designer | A visual style guide and editable assets |
| `fullstack` | Full-stack engineer | One complete feature from user input to stored result |
| `frontend` | Frontend engineer | A screen connected to the API, including failure states |
| `backend` | Backend engineer | A working endpoint with input validation and persistence |
| `database` | Database engineer | A schema and a tested migration plan |
| `data` | Data engineer | A reproducible process for preparing data |
| `model` | ML engineer | A model integration with failure handling and cost estimates |
| `evaluation` | AI evaluator | An evaluation dataset and quality baseline |
| `qa` | Independent QA tester | Results from following the user's steps, with reproducible defects |
| `ops` | Operations engineer | A build, deployment rehearsal and rollback instructions |

### Example team selections

| Project | Arguments | Why |
| --- | --- | --- |
| Offline expense tracker | `--roles fullstack qa` | One engineer can cover the full interaction. QA verifies the total after a reload. |
| Web app with a separate API | `--roles ui frontend backend qa` | A designer prototypes the journey while the two engineers agree on the API. |
| Model-backed service | `--roles backend data model evaluation qa` | The evaluation engineer measures model quality. QA checks the complete service. |

Review the [role templates](../skills/software-project-launcher/assets/team-templates/roles.json) before adapting responsibilities. The [installation guide](../INSTALL.md) explains how to create or reuse dedicated chats and verify their replies.

---

## 中文示例

先明确用户能验收的第一个结果，再选择能交付该结果并独立测试的最小团队。Studio 筹备工作区负责前期规划，各产品项目单独维护需求、决策、分工和进度。

### Studio 的四个筹备岗

| 岗位 | 配置 | 首次交付 |
| --- | --- | --- |
| 软件项目总负责人 | [software-project-lead](../agents/software-project-lead.toml) | 汇总需求、确认目标并安排项目交接 |
| 软件产品经理 | [software-product-manager](../agents/software-product-manager.toml) | 首版范围和具体的验收条件 |
| 软件技术架构师 | [software-architect](../agents/software-architect.toml) | 架构建议、关键取舍和可行性验证方法 |
| 软件团队搭建员 | [software-team-builder](../agents/software-team-builder.toml) | 已有岗位、缺少的能力和实际配置进度 |

### 产品项目可选的十四个岗位

运行 `launch.py --roles` 时使用下表中的岗位标识，至少选择一个开发岗和独立测试岗（`qa`）。启动器会自动加入项目开发负责人（`lead`），由他在交接后持续推进这个产品。

| 标识 | 岗位 | 首次交付例子 |
| --- | --- | --- |
| `lead` | 项目开发负责人 | 工作分配、依赖关系和下一次验收目标 |
| `product` | 产品经理 | 需求优先级与可逐条验收的首版范围 |
| `architect` | 技术架构师 | 组件边界与首条数据流示意图 |
| `ui` | UI 设计师 | 关键操作路径的可点击预览 |
| `art` | 美术设计师 | 视觉规范和可编辑素材 |
| `fullstack` | 全栈工程师 | 从用户输入到结果保存的完整功能 |
| `frontend` | 前端工程师 | 已连接接口的页面以及失败状态处理 |
| `backend` | 后端工程师 | 可调用的接口、输入校验与数据持久化 |
| `database` | 数据库工程师 | 表结构与经过演练的迁移方案 |
| `data` | 数据工程师 | 可复现的数据处理流程 |
| `model` | 模型工程师 | 模型接入、失败处理及成本估算 |
| `evaluation` | AI 评测工程师 | 评测集和质量基线 |
| `qa` | 独立测试验收 | 按用户操作复测的结果与缺陷复现步骤 |
| `ops` | 部署运维工程师 | 构建、部署演练与回滚步骤 |

### 组队示例

| 项目 | 参数 | 分工依据 |
| --- | --- | --- |
| 离线记账本 | `--roles fullstack qa` | 一位工程师负责整个操作流程，测试岗独立验证刷新后的合计。 |
| 前后端分工的网页应用 | `--roles ui frontend backend qa` | 设计师准备原型，前后端工程师同步约定接口。 |
| 使用模型的服务 | `--roles backend data model evaluation qa` | 评测岗衡量模型质量，测试岗检查完整服务。 |

调整职责前可先查看[岗位模板](../skills/software-project-launcher/assets/team-templates/roles.json)。[安装指南](../INSTALL.md)说明了如何创建或复用专用聊天，以及如何核对各岗位的回复。[记账本示例](../examples/first-project.md#中文示例)展示了完整交接流程。
