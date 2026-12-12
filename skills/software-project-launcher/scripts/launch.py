"""Prepare a standalone software project. Running without --apply is read-only."""
import argparse
import json
import os
from pathlib import Path
import runpy
import sys

BASE = Path(__file__).resolve().parents[1]
# Source checkout: skills/<name>. Installed workspace: .agents/skills/<name>.
WORKSPACE = BASE.parents[1]
if WORKSPACE.name == ".agents":
    WORKSPACE = WORKSPACE.parent
TEMPLATES = BASE / "assets/team-templates"
ROLES = json.loads((TEMPLATES / "roles.json").read_text(encoding="utf-8"))
TEAM = runpy.run_path(str(TEMPLATES / "setup_team.py"))
RECORDS = runpy.run_path(str(BASE / "scripts/init_project.py"))
DOCUMENTS = RECORDS["document_set"]
PLAN = Path("team/launch.json")
ROSTER = Path("team/团队.md")

ENGLISH_ROLES = {
    "lead": ("Project lead", "Coordinate work, record decisions, verify handoffs and report the next milestone."),
    "product": ("Product manager", "Translate user goals into a release scope, user flows and observable acceptance criteria."),
    "architect": ("Software architect", "Choose the technical approach and define components, interfaces and operating constraints."),
    "ui": ("UI designer", "Design screen layouts, interaction states and a clickable prototype for review."),
    "art": ("Visual designer", "Create a visual language, icons, illustrations and reusable assets."),
    "fullstack": ("Full-stack engineer", "Implement and integrate the interface, application logic and data storage."),
    "frontend": ("Frontend engineer", "Build the approved interactions, connect the API and test the client."),
    "backend": ("Backend engineer", "Build service endpoints, enforce permissions and test data integrity."),
    "database": ("Database engineer", "Design schemas, constraints and indexes. Rehearse migrations and recovery."),
    "data": ("Data engineer", "Document sources, validate quality and provide reproducible data pipelines."),
    "model": ("ML engineer", "Select and integrate the model, measure cost and latency, and document fallback behavior."),
    "evaluation": ("AI evaluator", "Independently check model quality, stability and regressions on held-out examples."),
    "qa": ("Independent QA tester", "Test the prototype and working build through real entry points. Report failures and retest fixes."),
    "ops": ("Operations engineer", "Verify builds, configuration, monitoring and rollback procedures in an authorized environment."),
}


def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode()


def target(path, lang="zh"):
    en = lang == "en"
    if os.name != "posix" or sys.version_info < (3, 9):
        raise ValueError("Use Python 3.9+ with POSIX directory operations." if en else
                         "需要 Python 3.9+ 和支持 POSIX 目录操作的环境。")
    path = path.expanduser()
    if not path.is_absolute() or ".." in path.parts or path.name.startswith(".") or not path.name:
        raise ValueError("Use an absolute path without parent traversal or a hidden project name." if en else
                         "使用新项目的绝对路径，不能包含上级跳转或隐藏目录作为项目名。")
    if not path.name.isprintable() or path.name.strip() != path.name:
        raise ValueError("Avoid control characters and leading or trailing spaces in the project name." if en else
                         "目录名不能包含控制字符或首尾空格。")
    if path.is_symlink() or not path.parent.is_dir():
        raise ValueError("Select an existing parent and avoid a symlink at the project root." if en else
                         "请选定已有的父目录，目标不能是符号链接。")
    path = path.resolve()
    if (path in (Path.home().resolve(), WORKSPACE) or
            {p.casefold() for p in path.parts} & {".codex", ".agents", ".git", ".agent-runtime"}):
        raise ValueError("Use a separate project directory." if en else "请使用独立的项目目录。")
    # Avoid nesting real projects inside the recruiting workspace.
    if WORKSPACE in path.parents and not path.is_relative_to(WORKSPACE / ".tmp"):
        raise ValueError("Create the new project outside the studio workspace." if en else "请把新项目放在筹备工作区之外。")
    return path


def english_records(name, args):
    docs = DOCUMENTS(name, args.goal, args.flow, "en")
    docs["PROJECT.md"] = f"""# {name}

## Who will use this and when

{args.audience}

## Expected outcome

{args.goal}

## First release and exclusions

{args.scope}

## First acceptance scenario

{args.flow}

## Requirements and preview

The project lead tracks requirements, prototype versions, review outcomes and evidence here. See STATE.md for open questions.
"""
    docs["DECISIONS.md"] += f"""
## Proposed technical approach

{args.architecture}

Record which decisions the user confirmed, the affected versions and the scope of approval. Keep unconfirmed proposals open.
"""
    docs["STATE.md"] = f"""# {name} · Status

## Kickoff and handoff

The project is at the team setup stage. If using dedicated chats, verify actual replies. Desktop checks are recorded in team/chat-agents.json when available.

The project lead tracks the current build, entry point, verification results and next step here.

## Open questions and blockers

{args.pending}

## Next step

Review the acceptance scenario in PROJECT.md. Use the confirmed scope in DECISIONS.md to plan a preview or sample inputs and outputs.
"""
    docs["AGENTS.md"] = """# Project collaboration

- Use English for questions, handoffs and project records unless the user requests another language. The role files contain Chinese instructions. Follow the responsibilities described there and work in English.
- When resuming work, read PROJECT.md, STATE.md, DECISIONS.md and the team roster in team/. Follow ROADMAP.md and reuse prior answers. The project lead asks one question at a time, preferably with clickable choices, then waits for the reply.
- Read the configuration and Skill for your assigned role. Only create chats or send messages when the user explicitly requests those actions. Check for existing chats first. Distinguish role files, temporary tasks, opened chats, verified replies and tested features.
- Keep team/launch.json, team/chat-agents.json and local snapshots private. Review all project documents before sharing.
- Define each task's inputs, files, acceptance criteria and handoff owner. Avoid concurrent edits to the same file and preserve others' work. The lead records progress and decisions. Track open issues in STATE.md.
- For UI work, provide a screen list and interactive preview, marking simulated data. Wait for the user to approve the preview and authorize implementation. For other projects, agree on example inputs and outputs. Reuse existing approvals. Independent QA checks the actual entry point, reports issues to the owner and retests fixes.
- Keep dependencies isolated per project and reuse package caches. Store drafts in task-specific folders under .tmp/. Never copy data or credentials from another project. Only share, deploy or clean up files within the user's authorization.
"""
    return docs


def build(root, args):
    en = args.lang == "en"
    roles = list(dict.fromkeys([*args.roles, "lead"]))
    if "qa" not in roles or not set(roles) & {"fullstack", "frontend", "backend", "model", "data", "database"}:
        raise ValueError("Include qa and at least one engineering role. Use setup_team.py to add individual roles." if en else
                         "完整启动需要实际开发岗和独立测试岗。单独增岗用 setup_team.py。")
    roles = [r for r in roles if r != "lead"] + ["lead"]
    name = root.name
    brief = {k: getattr(args, k) for k in ("goal", "audience", "scope", "flow", "architecture", "pending")}
    plan = {"schema_version": 1, "project": str(root), "brief": brief, "roles": roles}
    if en:
        plan["lang"] = "en"
    files = {PLAN: encode(plan)}
    docs = english_records(name, args) if en else chinese_records(name, args)
    if en:
        roster = ["# Project team", "",
                  "The project lead coordinates handoffs. Independent QA verifies the result.",
                  "If desktop checks have run, see chat-agents.json for the latest status.", "",
                  "Role files currently use Chinese. To start a dedicated chat, replace ROLE below with the selected role key.", "",
                  "> Work in English as dev-ROLE for this project. Read AGENTS.md, .codex/agents/dev-ROLE.toml, "
                  ".agents/skills/dev-ROLE/SKILL.md, PROJECT.md, DECISIONS.md and STATE.md. "
                  "Confirm your responsibilities, first deliverable and acceptance scenario. "
                  "For this first reply, leave all files and other chats unchanged.", ""]
    else:
        roster = ["# 项目团队", "", "按岗位查阅对应的基础 Skill。如已通过桌面清单核对，查看 team/chat-agents.json。",
                  "项目开发负责人接收所有岗位的交付并统一汇报。独立测试岗负责复核。", ""]
    skill, config = ("Skill", "Role configuration") if en else ("基础 Skill", "岗位配置")
    for role in roles:
        spec = ROLES[role]
        files.update(TEAM["render"](role, spec))
        title, scope = ENGLISH_ROLES[role] if en else (spec["title"], spec["scope"])
        roster.extend([f"## {title} · dev-{role}", "", scope, "",
                       f"[{skill}](../.agents/skills/dev-{role}/SKILL.md) · [{config}](../.codex/agents/dev-{role}.toml)", ""])
    docs[ROSTER.as_posix()] = "\n".join(roster)
    files.update({Path(k): v.encode() for k, v in docs.items()})
    return files


def chinese_records(name, args):
    docs = DOCUMENTS(name, args.goal, args.flow)
    docs["PROJECT.md"] = f"""# {name}

## 谁在什么场景使用

{args.audience}

## 预期结果

{args.goal}

## 首版范围和暂不做的内容

{args.scope}

## 首次验收时要能完成

{args.flow}

## 需求与预览

由项目开发负责人维护需求、原型版本、评审结论及证据链接。待定项见 STATE.md。
"""
    docs["DECISIONS.md"] += f"""
## 立项时的技术建议

{args.architecture}

技术建议不代表用户批准。如已确认具体技术或原型，记录原话、版本及适用范围后沿用。
"""
    docs["STATE.md"] = f"""# {name} · 当前进度

## 立项与团队交接

初始阶段为组队。若使用专用聊天，按实际回复核实就绪情况。桌面核验记录在 team/chat-agents.json。
团队到齐后由项目开发负责人继续维护本文件，记录版本、可体验入口、验证结果及下一步。

## 待决定事项与阻塞

{args.pending}

## 下一步

核实 PROJECT.md 中的验收路径。按 DECISIONS.md 已确认范围安排预览或输入输出样例。
"""
    docs["AGENTS.md"] = """# 项目协作

- 收到“继续”时先读 PROJECT.md、STATE.md、DECISIONS.md 和 team/团队.md。按 ROADMAP.md 接续，已回答的需求不重复问。项目开发负责人统一向用户沟通，选择题每次只问一题，优先可点击，收到回答后再继续。
- 本项目专用聊天直接负责本岗。先读自己的配置与基础 Skill。仅在用户明确要求时创建专用聊天或发送消息，行动前按当前项目和已有记录查重。文件、临时子任务、已打开聊天、初始化通过和功能已实测分别记录。
- 立项与聊天记录含本机路径、需求及会话信息。公开项目前排除 team/launch.json、team/chat-agents.json 和本地快照，并核对业务文档能否公开。
- 分派前明确输入、可写文件、验收条件和接手人。并行任务不同时改同一文件。保留其他人的修改。项目负责人更新进度与决策，关键决定需写明依据。未确认事项留在 STATE.md。
- 界面产品先做逐页清单和可交互预览，明确模拟数据。用户认可预览并同意制作后才开始正式实现。无界面产品先对齐输入输出和验收样例。已批准的范围直接接续。独立测试岗从实际入口验收，失败项交回原岗修复复测。
- 依赖环境按项目隔离，复用包管理器和缓存。草稿放在 .tmp/ 的任务子目录。不得复制其他项目的数据或凭据。未获授权不外发、部署或清理文件。
"""
    return docs


def prepare(root, files, apply, lang="zh"):
    en = lang == "en"

    def display(path):
        return "team/ (team roster)" if en and path == ROSTER else str(path)

    def missing(path):
        try:
            return TEAM["missing"](root, path, files[path])
        except ValueError as exc:
            if en:
                raise ValueError(f"Conflict at {display(path)}. Check the existing file before retrying.") from exc
            raise

    exists = root.exists()
    if exists and not root.is_dir():
        raise ValueError("A file already occupies the target path." if en else "目标已被文件占用。")
    if exists and missing(PLAN):
        raise ValueError("The directory already exists without a matching launch record. Check the existing project." if en else
                         "目录已存在且无匹配的立项记录。请核对已有项目，勿覆盖。")
    pending = [path for path in files if not exists or missing(path)]
    print(("Resume project" if exists else "New project") if en else ("接续立项" if exists else "新项目"), root)
    for path in pending:
        print("Would add" if en else "计划新增", display(path))
    if not apply:
        print("Preview complete. No files written." if en else "预览结束，未写入。")
        return
    if not exists:
        root.mkdir(mode=0o700)
    for path in pending:
        with TEAM["parent_fd"](root, path, True) as fd:
            new = os.open(path.name, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW,
                          0o600 if path == PLAN else 0o644, dir_fd=fd)
            with os.fdopen(new, "wb") as dst:
                dst.write(files[path])
    if en:
        print(f"Added {len(pending)} files. Local setup complete. Chat creation and verification are separate, optional steps.")
    else:
        print(f"已新增 {len(pending)} 个文件。仅完成本地配置。需专用聊天时按用户授权另行创建并核验。")


def main():
    base, lang = RECORDS["language_parser"]()
    en = lang == "en"
    p = argparse.ArgumentParser(parents=[base], allow_abbrev=False, description=(
        "Create a standalone project from a first-release brief." if en else "根据已明确的首版需求生成独立项目。"))

    def field(value):
        return RECORDS["single_line"](value, lang)

    p.add_argument("--project", type=Path, required=True,
                   help="Absolute path for the new project" if en else "尚不存在的新项目绝对路径")
    for key, desc, note in [("goal", "Expected outcome", "要达成的结果"),
                            ("audience", "Who will use it and when", "使用者与场景"),
                            ("scope", "First release scope and exclusions", "首版范围与排除项"),
                            ("flow", "First acceptance scenario", "首条可验收路径"),
                            ("architecture", "Technical approach and constraints", "技术建议和约束")]:
        p.add_argument("--" + key, type=field, required=True, help=desc if en else note)
    p.add_argument("--pending", type=field, default="No open questions recorded." if en else "当前没有记录的待定项。",
                   help="Open questions and blockers" if en else "待定项与阻塞")
    p.add_argument("--roles", nargs="+", required=True, choices=tuple(ROLES),
                   help="Include qa and an engineering role. The lead is added automatically." if en else "实际需要的岗位，自动加入项目开发负责人")
    p.add_argument("--apply", action="store_true",
                   help="Add missing files without overwriting existing ones" if en else "新建缺失文件，不覆盖任何已有文件")
    a = p.parse_args()
    try:
        root = target(a.project, lang)
        prepare(root, build(root, a), a.apply, lang)
    except (OSError, ValueError) as err:
        sys.exit(f"Launch stopped. {err}" if en else f"立项停止。{err}")


if __name__ == "__main__":
    main()
