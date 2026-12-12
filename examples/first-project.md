# PocketLedger · From an idea to a three-role project

[English walkthrough](#english-walkthrough) · [中文示例](#中文示例) · [Example script](ledger.py) · [Role guide](../docs/roles.md)

## English walkthrough

> I want a personal expense tracker that works offline.

The launch lead already knows who will use it and that it needs to work offline. Three questions, asked one at a time, turn that request into a testable first release.

| Launch lead | User |
| --- | --- |
| What should you see as soon as you enter an expense? | How much I spent today. |
| Would today's entries and the total cover your needs for now? | Yes. Only CNY. We can skip categories and charts. |
| Where should your entries be available when you come back? | On this device. They should survive a reload. |

**Acceptance criteria.** Start with an empty ledger. Enter CNY 12.50 and CNY 7.80. Reload the page. Both entries should still appear, totaling **CNY 20.30**. Enter −1.00. The page should show an error and leave the entries and total unchanged.

A full-stack engineer (`fullstack`) can build the single-page preview and later implement storage. An independent tester (`qa`) checks the same steps through the interface. The project lead (`lead`) records decisions and coordinates the handoff. Browser storage and integer cents are proposed technical choices. Accounts and synchronization can wait.

### Run the local example

From the repository root, run the command below. Use a new or empty directory outside this checkout. Its parent directory must exist. English is the default. To select it explicitly, append `--lang en`.

```sh
python3 examples/ledger.py "$HOME/StudioDemo"
```

The script installs the tools in `StudioDemo/Studio/`, previews the project, then creates `StudioDemo/PocketLedger/`. It runs the same launch command again. Look for `PASS` after it checks the brief, team, **13 project files** and unchanged contents and modification times. Use a fresh directory for another run of the entire example.

| Files in `PocketLedger/` | What to check |
| --- | --- |
| `PROJECT.md` | The scope and the CNY 20.30 acceptance case |
| `DECISIONS.md` and `STATE.md` | The proposed storage approach and the pending prototype review |
| `ROADMAP.md` and `AGENTS.md` | The milestones and team working agreements |
| `team/团队.md` and `team/launch.json` | The roster and the original project brief |
| `.codex/agents/` and `.agents/skills/` | One agent configuration and one Skill file for each of the three roles |

The English project keeps the roster filename `team/团队.md` and the original Chinese role configurations and Skills. The roster describes each role in English. The example verifies project setup. Desktop chat creation and a working expense tracker are separate steps.

<details>
<summary>Run the installer and launcher separately</summary>

For a separate first run, use a fresh directory. Omit the final `--apply` to preview the project. The installer still creates the Studio workspace.

```sh
DEMO="$HOME/StudioManualDemo"
mkdir "$DEMO" &&
python3 install.py --target "$DEMO/Studio" --apply &&
python3 "$DEMO/Studio/.agents/skills/software-project-launcher/scripts/launch.py" \
  --project "$DEMO/PocketLedger" --lang en --roles fullstack qa \
  --audience "One person tracking daily expenses offline on one device." \
  --goal "Record an expense and see today's total immediately." \
  --scope "Add CNY expenses and show today's entries and total. Defer accounts, sync, categories and charts." \
  --flow "Start empty. Enter 12.50 and 7.80 CNY. Reload to see two entries and 20.30 CNY. Reject -1.00 without changing the total." \
  --architecture "Consider browser storage and integer cents for calculations." \
  --pending "The user needs to review a clickable prototype before authorizing implementation." \
  --apply
```

</details>

### Hand off to the desktop team

In the Studio workspace, give the launch lead the full path to `PocketLedger` and the following message.

> Resume PocketLedger using the requirements in PROJECT.md. Verify the primary folder. Create or reuse dedicated full-stack, QA and project lead chats in this project. Check the replies and send me the project lead's chat link.

For manual setup, open `PocketLedger` as a separate desktop project. Check for existing chats first. For each missing role, open a chat in the project and replace every occurrence of `fullstack` below with `qa` or `lead` as appropriate. Initialize the project lead last.

> Act as dev-fullstack. Read AGENTS.md, .codex/agents/dev-fullstack.toml, .agents/skills/dev-fullstack/SKILL.md, PROJECT.md, STATE.md, DECISIONS.md and team/团队.md. Reply in English with the project name, Skill path, first deliverable and acceptance check. Wait for the next task before implementing anything.

Verify each chat's project and actual response. Ask the project lead for a clickable preview. After you approve the preview and authorize implementation, the engineer can add storage. QA should repeat the acceptance steps in the working application and record what survives a reload.

---

## 中文示例

> 我想做个离线记账本，自己用。

总负责人已经知道“自己用”和“离线”，接下来一次只问一个影响首版范围的问题。

| 总负责人 | 用户 |
| --- | --- |
| 记完一笔支出，你最想马上看到什么？ | 今天一共花了多少钱。 |
| 首版有当天明细和合计就够了吗？ | 够了。只记人民币，先不做分类和图表。 |
| 重新打开时，需要在哪些设备上看到这些记录？ | 同一台设备就行，刷新后要保留。 |

**首版验收目标**　从空账本开始，依次记入 12.50 元和 7.80 元。刷新后仍有两笔，合计 **20.30 元**。输入 −1.00 元时提示错误，明细和合计都不变。

全栈工程师（`fullstack`）负责单页预览和后续存储功能，独立测试岗（`qa`）通过真实界面复核，项目开发负责人（`lead`）记录决策并协调交接。浏览器本地存储和以整数分计算金额是技术建议。登录和同步留到以后。

### 在本机复现

从仓库根目录执行下面的命令。选择仓库外尚不存在或空白的目录，父目录须已存在。使用 `--lang zh` 生成中文版。

```sh
python3 examples/ledger.py "$HOME/StudioDemoZH" --lang zh
```

脚本把工具安装到 `StudioDemoZH/Studio/`，预览项目后创建同级的 `StudioDemoZH/PocketLedger/`。它会用同样的参数再次运行，核对需求、岗位和 **13 份项目文件**，确认文件内容和修改时间都没变后显示 `PASS`。重跑整个示例时请换一个空目录。

| `PocketLedger/` 中的文件 | 核对内容 |
| --- | --- |
| `PROJECT.md` | 首版范围和合计 20.30 元的验收例子 |
| `DECISIONS.md` 与 `STATE.md` | 存储方案建议与待评审的原型 |
| `ROADMAP.md` 与 `AGENTS.md` | 里程碑与团队协作规则 |
| `team/团队.md` 与 `team/launch.json` | 岗位分工与立项时的需求 |
| `.codex/agents/` 与 `.agents/skills/` | 三个岗位各自的配置和基础 Skill |

本次演示只核验项目资料。桌面聊天和记账应用需要在后续步骤中创建和实现。

<details>
<summary>分别执行安装和项目生成命令</summary>

下面是另一种首次运行方式。请换一个空目录。去掉最后一个 `--apply` 可以只预览业务项目，安装器仍会创建 Studio 筹备工作区。

```sh
DEMO="$HOME/StudioManualDemoZH"
mkdir "$DEMO" &&
python3 install.py --target "$DEMO/Studio" --apply &&
python3 "$DEMO/Studio/.agents/skills/software-project-launcher/scripts/launch.py" \
  --project "$DEMO/PocketLedger" --lang zh --roles fullstack qa \
  --audience "个人在一台设备上离线记录每天的开销。" \
  --goal "记下一笔支出，立即看到今天的合计。" \
  --scope "添加人民币支出，显示当天明细和合计。暂不做账户、同步、分类或图表。" \
  --flow "从空账本依次记入 12.50 元和 7.80 元。刷新后仍有两笔，合计 20.30 元。拒绝 -1.00 元，合计不变。" \
  --architecture "建议在本机浏览器中存储，以整数分计算金额。" \
  --pending "等待用户评审可点击原型并决定是否开始正式实现。" \
  --apply
```

</details>

### 在桌面端交接

在 Studio 筹备工作区里向总负责人发送下面的话，附上刚生成的 `PocketLedger` 完整目录路径。

> 接续已有的 PocketLedger，沿用 PROJECT.md 的需求。请核对主目录，给这个项目建立或复用全栈、独立测试和项目开发负责人三个专用聊天。核实各岗回复后，把负责人聊天入口发给我。

若只能手动建聊，在桌面端将 `PocketLedger` 加为独立项目。先查重，再为缺少的岗位逐一建聊。按岗位将下面提示词中每处 `fullstack` 都替换为 `qa` 或 `lead`。最后初始化项目开发负责人。

> 请担任本项目的 dev-fullstack。读取 AGENTS.md、.codex/agents/dev-fullstack.toml、.agents/skills/dev-fullstack/SKILL.md、PROJECT.md、STATE.md、DECISIONS.md 和 team/团队.md。用中文回复项目名、所读 Skill 路径、首个交付和验收方法。先不要实现功能。

核对各聊天的归属和实际回复后，请项目开发负责人提供可点击预览。你认可预览并同意实现后，再让工程师接入真实存储。独立测试岗在可运行的应用中复走验收步骤，记录刷新后实际看到的结果。
