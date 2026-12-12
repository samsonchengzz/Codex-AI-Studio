# Create a project and verify its team

Use Python 3.9+ from the planning workspace. Choose an absolute project path outside the planning folder. Start with a preview, then append `--apply` to the same command when the user has requested creation. Use separate arguments for all user-supplied text.

```sh
SKILL=.agents/skills/software-project-launcher
PROJECT="$(dirname "$PWD")/PocketLedger"
python3 "$SKILL/scripts/launch.py" --lang en --project "$PROJECT" \
  --audience "One person keeping an offline ledger" --goal "See today’s total after each expense" \
  --scope "Record expenses on one device. Defer sync." --flow "Add 12 and 8. Reload and verify 20." \
  --architecture "Local browser storage" --pending "Prototype review" --roles fullstack qa
```

- Keep generated notes and private identifiers in the product workspace. For an existing project, read the current records and avoid recreating the team.
- To prepare manual prompts after creation, run `python3 "$SKILL/scripts/team_status.py" --project "$PROJECT" --manual`. Match existing chats first, initialize the missing roles, then hand off to the lead. File generation does not open chats.
- For an explicitly requested desktop setup, match one primary folder and project ID. Check all active and archived chat pages and verify the status of each role. Use the host's tools only for the requested operations. Without those tools, provide manual prompts.
- Pass a minimized JSON snapshot to `team_status.py --project "$PROJECT" --snapshot "$SNAPSHOT"` with `projects` (hostId, projectKind, projectId, path), `threads` (id, title, projectId, hostId, cwd, archived) and `complete` set to true only after a full check. Add role, opened and evidence only after checking the real response. Use `--apply` to save the verified registry. Recheck before retrying. Hand off only the milestones and roles actually verified.

---

# 本地生成及可选桌面流程

从安装工作区根目录运行以下命令。Python 3.9+，需要支持 POSIX 目录操作。用户只想讨论时无需创建任何文件。授权范围明确后，由一位操作者执行。

## 1  确定目录和分工

从用户给出的信息整理项目名、使用者、目标、首版边界、验收路径和技术建议。按[岗位指南](software-team-builder.md)选人。检查父目录、已有项目和团队。默认建议把产品目录放在安装工作区的旁边，使用用户选定的路径。目录已有工程时先阅读原有记录并接续，勿重建。

## 2  生成新项目

示例在现有工作区的同级目录生成一个项目。将每个参数替换为确认过的内容，使用独立参数传入，避免把用户文本直接拼接成 shell 代码。项目父目录必须存在。先预览，再在委托范围内对同一命令追加 `--apply`。

```sh
SKILL=.agents/skills/software-project-launcher
PROJECT="$(dirname "$PWD")/PocketLedger"
python3 "$SKILL/scripts/launch.py" --lang zh --project "$PROJECT" \
  --audience "个人用户离线记录日常开销" --goal "当天就能看清花费" \
  --scope "新增支出并显示合计，暂不做云同步" --flow "依次录入 12 和 8，刷新后当天合计为 20" \
  --architecture "浏览器本地存储" --pending "货币显示格式待定" --roles fullstack qa
```

脚本在产品目录生成项目规则、四份工作记录、团队分工、立项快照以及各岗配置与基础 Skill。已有内容不同或路径冲突会中止。中断后先核对已有文件，同一份未改动的计划可补齐缺失文件。项目有人工编辑后直接阅读和维护现有记录。为既有项目补工作记录可用 [init_project.py](../scripts/init_project.py) 的 `--project` 参数预览，再按需追加 `--apply`。

将已确认的细节写入项目文档，追加首个交付、协作边界和验收办法到 team/团队.md。team/launch.json 含绝对路径和需求，team/chat-agents.json 含聊天标识，两者和桌面快照均应留在本机。公开业务资料前单独审查。

## 3  选择接续方式

- 仅委托本地配置时，交付目标目录及项目开发负责人的岗位文件。用户可在该项目中要求按岗位工作。
- 用户明确要求专用聊天，桌面工具可用时走第 4 步。创建专用聊天和向已有聊天发送消息分别核实用户授权，宿主的操作权限仍然适用。
- 无法访问项目或聊天管理工具时，提供下面的手动入口。保留当前进度并明确说明哪些工作尚未核验。

### 手动初始化

在安装工作区运行以下只读命令。沿用第 2 步的 `SKILL` 与 `PROJECT`，后者必须指向实际生成的项目。

```sh
python3 "$SKILL/scripts/team_status.py" --project "$PROJECT" --manual
```

输出 `manual` 数组，每岗包含 `role`、`title` 和 `prompt`。提示词覆盖立项时选定的所有岗位，并未自动查重。用户在桌面端以目标目录打开项目，先确认是否已有同职责聊天。复用已有岗位，缺少时按标题创建，发送对应提示词。先核对各岗回复，再初始化项目开发负责人。没有可验证的聊天清单时，可将人工核对的结果和缺口写到 STATE.md，避免填入虚构的 ID 或伪造聊天就绪状态。

## 4  可选的本地桌面联动

仅当当前宿主提供相应工具时执行。以下名称描述工具用途，实际入口按宿主发现结果选择。本地脚本不会与桌面端或网络通信。

1. 在 `list_projects` 中按规范化的本机主目录匹配，确认项目 ID 唯一。若用户委托新建桌面项目而无注册记录，优先使用正式的项目创建界面，将实际目录作为主目录。需要用户确认信任时说明这一小步，再重新核对。打开目录成功无法证明已注册。出现多个候选时先查明，不能只按项目名判断。
2. 查询 `list_threads` 全部历史分页，包括活跃和归档列表。仅保留目标项目的信息。核实改名、同名和已登记岗位的实际职责，避免重复创建。
3. 通过标准输入或本地私有文件向 [team_status.py](../scripts/team_status.py) 提供精简的 JSON 快照。工具仅核对输入之间的一致性，操作者负责核实来源与实际回复。快照结构如下。

| 字段 | 取值 |
| --- | --- |
| `projects` | 数组，保留可能匹配的本机项目的 `hostId`、`projectKind`、`projectId`、`path`。本版仅支持前两者均为 `local` 的项目 |
| `complete` | 已查完所有分页和同职责岗位后才置为 `true` |
| `threads` | 数组，保留 `id`、`title`、`projectId`、`hostId`、`cwd`，依归档状态填布尔值 `archived`。查完无聊天时填空数组 |
| 每个聊天的补充字段 | 身份核实后填 `role`，取立项中的岗位键。实际打开后填 `opened` 为 `true`。核实岗位、技能路径和验收路径后，才在 `evidence` 填写脱敏的真实初始化回复摘要 |

```sh
python3 "$SKILL/scripts/team_status.py" --project "$PROJECT" --snapshot "$SNAPSHOT"
```

`SNAPSHOT` 指向本次私有快照。追加 `--apply` 可将本轮核验结果保存到目标项目的 team/chat-agents.json，该文件由脚本维护，人工备注放在 team/团队.md。冲突、归档和目录错配先核实处理。已有聊天缺少回执时标记为待核验，不另外新建。

4. 在用户明确委托范围内，按返回的 `create_thread` 数组逐个调用桌面工具。再次核对项目 ID、岗位和提示词。每次创建后记录 ID，通过 `wait_threads` 或 `read_thread` 等能力等待并核对真实回执，打开聊天检查归属。状态未知时先重查。更新快照并复核，其他岗位就绪后才会返回开发负责人建聊参数。
5. `registry.team_ready` 为真且有真实证据时，记录负责人接手的里程碑、待补事项和下一步，交付真实聊天入口。核对受阻时保留已完成的部分，报告待核验岗位和继续方式。
