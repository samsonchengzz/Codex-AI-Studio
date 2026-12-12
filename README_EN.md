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
