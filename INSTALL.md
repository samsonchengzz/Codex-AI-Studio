# Installing Codex-AI-Studio

[Home](README.md) · [Example project](examples/first-project.md#english-walkthrough) · [中文安装](#中文安装)

Use Python 3.9+ on macOS or Linux. The automated suite runs on macOS and Ubuntu with Python 3.12. The installer and the example use the Python standard library and POSIX file operations. You can run them offline. For conversations and dedicated chats, use your own Codex account and desktop tools.

## Let Codex guide you

Extract the source and open the folder in Codex. Review the target directory and files before proceeding. Paste this in the source workspace.

> Read INSTALL.md and inspect install.py. Install Codex-AI-Studio into a separate Studio workspace under my home directory. Preview the changes, then apply and verify them if there are no conflicts. Keep existing files intact and leave global settings alone. Please create or reuse a dedicated chat in Studio for each of the four planning roles. Check their replies, then open the launch lead. If the desktop tools are unavailable, give me the manual prompts. Do not start a product yet.

## Install with the terminal

Run these commands from the extracted repository root.

```sh
python3 --version
python3 install.py --target "$HOME/Studio"
python3 install.py --target "$HOME/Studio" --apply
python3 install.py --target "$HOME/Studio" --check
```

The preview lists missing files. The installer adds them and skips byte-identical files. The check compares 18 installed files with the checkout. Four planning configurations live under `.codex/agents/`. The other 14 files are part of `.agents/skills/software-project-launcher/`. Existing AGENTS.md files remain untouched.

A conflicting file or linked configuration directory stops preflight. Inspect the differences or choose an empty workspace. To upgrade, compare any local edits against the new release before merging them.

## Start in Studio

Open **Studio** as the primary folder of a trusted Codex project. Launch directly with `$software-project-launcher` or reuse existing role chats. In a new planning chat, use the prompt below and the appropriate filename from the table.

> Work in English. Read the role file under .codex/agents/ and the entry point at .agents/skills/software-project-launcher/SKILL.md. Follow the corresponding role guide. Confirm the workspace and your responsibilities before starting any product work.

| Planning role | File to specify | First task |
| --- | --- | --- |
| Launch lead | `software-project-lead.toml` | Ask one question at a time and summarize the first milestone. |
| Product manager | `software-product-manager.toml` | Turn the desired result into an acceptance test. |
| Software architect | `software-architect.toml` | Check the proposed design, constraints and dependencies. |
| Team builder | `software-team-builder.toml` | Check for existing roles before creating new ones. |

Confirm each chat's actual workspace, Skill and reply. For a new product, ask the lead to write the project documents in English using `--lang en`. You can run the [sample project](examples/first-project.md#english-walkthrough) first.

## Manual handoff

After running the English demo from the README, print one initialization prompt per selected project role.

```sh
python3 "$HOME/StudioDemo/Studio/.agents/skills/software-project-launcher/scripts/team_status.py" \
  --project "$HOME/StudioDemo/PocketLedger" --manual
```

For your own project, use the launcher in the Studio workspace you installed and the absolute path to your product. Open the product as a separate desktop project. Check for existing chats, then use each missing role's `title` and `prompt` from the JSON output. Review the replies before the project lead takes over. This command only prints prompts.

## Privacy, migration and removal

- Keep the source, planning workspace and product in separate directories. Review project records before sharing. Exclude private briefs, desktop inventories, `team/launch.json` and `team/chat-agents.json` from public commits.
- You can reinstall the planning workspace elsewhere. Moving the product changes the path stored in its plan. Reconcile the new location and actual project membership before updating records.
- To uninstall, check the release file list and your local changes. Move only the files added by this installation out of the workspace. Keep pre-existing configuration, product files and chats unless you intend to remove them separately.

---

## 中文安装

### 交给 Codex

下载并解压后，在 Codex 里打开源码目录。检查你准备运行的文件和目标路径。把下面整段发送给 Codex 即可。把路径改成你希望保存筹备工作区的位置。

> 请先读 INSTALL.md，检查 install.py 的写入范围。把 Codex-AI-Studio 安装到我的个人目录下的 Studio 工作区。先预览，确认没有冲突后执行安装和 --check。不要覆盖现有配置或改全局目录。请在 Studio 工作区为软件项目总负责人、产品经理、技术架构师和团队搭建员各建立或复用一个专用聊天，并核对真实回复。如果桌面端不支持，给我各岗位的手动提示词。先不创建业务项目。

本地安装使用 Python 3.9 或更新版本及 POSIX 目录操作。建议先在 macOS 试用。文件安装和示例不需要账号、网络或第三方 Python 包。交互访谈等模型功能需要你自己的 Codex 环境。Skill、岗位说明与生成的工作文档以中文为主。桌面工具、授权和可用性取决于使用环境。

### 自己运行

在源码根目录用终端执行。建议把源码、筹备工作区和产品项目放在三个独立目录。

```sh
python3 --version
python3 install.py --target "$HOME/Studio"
python3 install.py --target "$HOME/Studio" --apply
python3 install.py --target "$HOME/Studio" --check
```

第一条安装命令只列计划。第二条添加缺少的文件，第三条逐一核对 18 个文件与当前版本是否一致。安装仅涉及四个 `.codex/agents/software-*.toml` 和 `.agents/skills/software-project-launcher/` 中的 14 个文件。不会改动已有的 AGENTS.md。若目标含不同内容、路径冲突或配置目录使用符号链接，先核对报告。换用独立目录，或对差异逐个手动合并。不同版本之间请先比较差异，安装器不会强行覆盖。

### 启动筹备团队

在桌面端把 **Studio** 设为一个项目的主目录。仅对你确认可信的目录启用项目配置。新建聊天时可以直接发送下表中的提示词。先检查已有的同职责聊天，能复用就复用。岗位配置与聊天各自独立，安装成功不会让聊天自动出现。

| 聊天 | 发送给它的第一句话 |
| --- | --- |
| 软件项目总负责人 | 请直接担任软件项目总负责人，读 .codex/agents/software-project-lead.toml 和 .agents/skills/software-project-launcher/SKILL.md，按配置读岗位指南。先简报职责，等我说想法。 |
| 软件产品经理 | 请按 .codex/agents/software-product-manager.toml 和 .agents/skills/software-project-launcher/SKILL.md 担任产品经理，核对分工并说明你怎样确定首版范围。 |
| 软件技术架构师 | 读取 .codex/agents/software-architect.toml 和 .agents/skills/software-project-launcher/SKILL.md，作为技术架构师说明你怎样选型和验证架构。 |
| 软件团队搭建员 | 读取 .codex/agents/software-team-builder.toml 和 .agents/skills/software-project-launcher/SKILL.md，担任团队搭建员，说明如何查重及核验岗位。先不要建立项目。 |

确认各自的工作目录、实际读取的文件和回复。也可以只使用一个聊天，输入 `$software-project-launcher` 和你的想法。需要为产品建立长期岗位聊天时，请在委托中明确提出。

### 常见问题

**为什么只看见项目文件？** 安装器不会调用桌面端。运行首页的记账本示例后，用下方命令查看各岗位提示词。若单独安装在 `$HOME/Studio`，把脚本路径开头的 `$HOME/StudioDemoZH/Studio` 改为 `$HOME/Studio`，并把 `--project` 改为实际产品目录。

```sh
python3 "$HOME/StudioDemoZH/Studio/.agents/skills/software-project-launcher/scripts/team_status.py" \
  --project "$HOME/StudioDemoZH/PocketLedger" --manual
```

打开目标项目后，按输出的 title 和 prompt 初始化缺少的岗位，负责人最后接手。实际回复和路径核对通过后，再登记进度。桌面工具可用时参照[桌面操作指南](skills/software-project-launcher/references/desktop-launch.md)。

**怎样迁移或退出？** 可以在别处重新安装筹备工作区并核对原有修改。产品目录的绝对路径会保存在立项记录里，移动后需先核实新主目录、项目 ID 和已有岗位归属，再更新对应记录。卸载时先用预览清单或发布文件核对归属，再将确认不需要、且由本次安装创建的文件移出工作区。保留用户原有配置和各产品目录。聊天和外部服务应分别管理。

**可以公开生成的项目吗？** 先审查文件。立项快照可能包含需求及绝对路径，聊天登记含项目和聊天标识。建议将 team/launch.json、team/chat-agents.json、桌面快照和临时资料排除在公开版本之外，逐项检查业务文档和截图。
