![Codex AI Studio · from a project brief to a team](assets/studio.svg)

# Codex-AI-Studio

By [@samsonchengzz](https://github.com/samsonchengzz) · [v0.1.0-beta.1](https://github.com/samsonchengzz/Codex-AI-Studio/releases/tag/v0.1.0-beta.1) · [MIT](LICENSE)

[![macOS and Ubuntu tests](https://github.com/samsonchengzz/Codex-AI-Studio/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/samsonchengzz/Codex-AI-Studio/actions/workflows/test.yml)

**Turn a product idea into a project brief, a testable milestone and a team in Codex.**

[Download the beta](https://github.com/samsonchengzz/Codex-AI-Studio/releases/download/v0.1.0-beta.1/Codex-AI-Studio-0.1.0-beta.1.zip) · [Watch the 60-second demo](assets/studio-demo-en.mp4) · [Install](INSTALL.md) · [Walkthrough](examples/first-project.md#english-walkthrough) · [14 roles](docs/roles.md) · [中文介绍](README.md#中文介绍)

> **You** — I want a personal expense tracker that works offline.  
> **Lead** — What should you see as soon as you add an expense?  
> **You** — How much I’ve spent today.

That answer sets the first milestone. Add 12.50 and 7.80, reload the page, and verify that the daily total is still 20.30. Charts and account sync can wait. A full-stack engineer owns the implementation, an independent tester checks the result, and a project lead keeps the decisions and handoff in one place.

## Run the example offline

From the extracted repository, run the following command with Python 3.9+ on macOS or Linux. Pick a new or empty folder outside the checkout.

```sh
python3 examples/ledger.py "$HOME/StudioDemo" --lang en
```

The demo installs the planning tools in `StudioDemo/Studio`, previews a project, and creates `StudioDemo/PocketLedger`. It runs the generator again and checks that file contents and modification times stay unchanged. Look for **PASS**. No account, network access or additional Python packages are needed for the demo.

| Explore the generated project | What to look for |
| --- | --- |
| `PROJECT.md` | The first release, deferred features and the acceptance test |
| `ROADMAP.md` and `STATE.md` | The next milestone, its owner and open questions |
| `DECISIONS.md` | What the team has proposed and what you have agreed to |
| `team/团队.md` | The English roster with links to each role's configuration and Skill |

The example creates **13 project files**. It stops before opening chats or implementing the expense tracker. [See the full walkthrough](examples/first-project.md#english-walkthrough).

## Start your own project

In the source folder, preview the installation, apply it and verify the result.

```sh
python3 install.py --target "$HOME/Studio"
python3 install.py --target "$HOME/Studio" --apply
python3 install.py --target "$HOME/Studio" --check
```

Open **Studio** as the primary folder of a trusted Codex project. Try this prompt.

> $software-project-launcher I want to make a receiving tool for a small shop. Ask one question at a time. Once we agree on the first release, create a separate project, generate its records in English and set up dedicated chats for the roles it needs. Show me a clickable preview before implementation.

Four planning agents help with discovery, product scope, architecture and team setup. Choose from [14 project roles](docs/roles.md) according to the work. A small local tool can start with three. An AI product might add data, model and evaluation specialists.

## What runs where

- **Local Python** previews and writes files, checks the supplied inventory and generates handoff prompts. The installer works offline and leaves existing files intact.
- **Codex** handles conversations and coordination. Dedicated chats require an explicit request and a host with project and chat management tools. The [manual setup](INSTALL.md#manual-handoff) works without those tools.
- **Languages** include English and Chinese project records and handoff prompts. The example defaults to English. Use `--lang en` with the underlying launcher for English output. Some internal agent instructions and role templates remain in Chinese.
- **Platforms** use POSIX file operations. The [automated suite](https://github.com/samsonchengzz/Codex-AI-Studio/actions/workflows/test.yml) runs on macOS and Ubuntu with Python 3.12. Desktop integration has separate requirements. Native Windows support is outside this beta.

Keep generated briefs, machine paths, chat identifiers and credentials out of public commits. [Optional integrations](skills/software-project-launcher/references/frameworks.md) are installed separately.

## Check the release

```sh
python3 -B -m unittest discover -s tests -v
```

Tests exercise the actual local installer and generator. Desktop tests use simulated inventories. Verify real chat membership and replies on your own host.

[Contribute](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)

---

## 中文介绍

作者 [@samsonchengzz](https://github.com/samsonchengzz) · [MIT 许可](LICENSE)

[观看 60 秒中文演示](assets/studio-demo.mp4) · [中文安装](INSTALL.md#中文安装) · [完整示例](examples/first-project.md#中文示例) · [岗位分工](docs/roles.md)

**先和一位负责人把想法聊清楚，再为每个项目组建自己的开发团队。**

比如你想做一个离线记账本。负责人问“记完一笔最想马上看到什么”，你说“今天一共花了多少钱”。这样，首版就可以先验证两笔支出、刷新后的合计和错误金额处理，图表和云同步留到以后。

### 先试一次

在下载并解压的源码目录打开终端。使用 Python 3.9+ 和一个不存在或空白的演示目录。

```sh
python3 examples/ledger.py "$HOME/StudioDemoZH" --lang zh
```

这条命令可以离线运行，无须安装额外的 Python 包。它会安装到 `StudioDemoZH/Studio`，预览并生成同级的 `PocketLedger`，再执行一次以检查是否意外改写文件。看到 `PASS` 后，打开这两份文件。

| 文件 | 你会看到 |
| --- | --- |
| `PocketLedger/PROJECT.md` | 首版要做什么。记录 12.50 元和 7.80 元，刷新后合计应为 20.30 元。 |
| `PocketLedger/team/团队.md` | 项目开发负责人、全栈工程师和独立测试岗的职责、配置与基础 Skill。 |

示例生成 13 份项目文件。它演示从需求到团队交接的准备工作，未实现记账应用，也不会创建桌面聊天。详见[完整示例与预期结果](examples/first-project.md#中文示例)。

### 用在你自己的项目里

下载源码后，打开 Codex 并发送下面这段话，或跟随[终端安装步骤](INSTALL.md#中文安装)。

> 请阅读 INSTALL.md 和 install.py，帮我在独立的 Studio 工作区安装 Codex-AI-Studio。预览后无冲突就安装并自检。请帮我在该工作区建立或复用四个筹备岗的专用聊天，核实后打开软件项目总负责人。如果没有桌面管理工具，给我手动操作提示。

在总负责人聊天里说出想法。也可以在已安装的工作区用一条消息启动。

> $software-project-launcher 我想做一个小店收货工具。请一次问我一个关键问题。确定首版后，帮我创建独立项目和所需岗位的专用聊天，先给我看预览。

| 阶段 | 负责人做什么 | 留下什么 |
| --- | --- | --- |
| 访谈 | 问清使用者、首版边界、验收例子 | PROJECT.md |
| 选型 | 对比实施方案，记录决定和待定项 | DECISIONS.md |
| 组队 | 选出需要的岗位，配置各自的 Skill | team/团队.md、岗位文件 |
| 交接 | 交给新项目自己的负责人，确认下一步 | ROADMAP.md、STATE.md |
| 评审与实现 | 有界面的产品先看可点击预览，确认后再开发和独立验收 | 按项目保存原型与测试证据 |

四个筹备岗负责统筹、产品、架构和组队。十四种[可选项目岗位](docs/roles.md)覆盖设计、研发、数据、AI、测试和运维。每个项目按实际需要选人。

### 当前支持范围

- **0.1.0-beta.1** 需要 Python 3.9+ 和 POSIX 目录操作。GitHub Actions 已在 macOS 和 Ubuntu 上通过 Python 3.12 自动测试，桌面建聊需单独验证。暂不支持原生 Windows。
- **本地脚本**负责预览、安装、生成文件、核对清单和准备岗位提示词。交互访谈需要用户自己的 Codex 环境。
- **专用聊天**需要用户明确委托以及宿主提供桌面管理工具。缺少工具时，使用[手动提示词](INSTALL.md#中文安装)接续。安装检查不会将生成文件计为聊天已就绪。
- **本地资料**可能包含需求、路径和聊天标识。请把产品目录与公开源码分开，分享前检查文件。[可选框架](skills/software-project-launcher/references/frameworks.md)均未捆绑。

### 验证和参与

```sh
python3 -B -m unittest discover -s tests -v
```

自动测试覆盖安装冲突、路径保护、十四岗配置和模拟桌面清单。桌面端创建与回执需要在实际环境中另行核验。[贡献指南](CONTRIBUTING.md) · [更新记录](CHANGELOG.md) · [MIT 许可](LICENSE)
