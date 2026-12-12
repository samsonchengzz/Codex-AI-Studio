"""Preview or add the four project records without changing existing entries."""
import argparse
from pathlib import Path


def english_documents(name, goal, flow):
    return {
        "PROJECT.md": f"""# {name} · Project brief

## Goal

{goal or "To be defined"}

## Who will use this and when

## First release and exclusions

## First acceptance scenario

{flow or "To be defined"}

## Requirements, screens and prototype versions
""",
        "ROADMAP.md": f"""# {name} · Roadmap

Start with one complete user journey. Adjust the milestones as the scope changes.

| Milestone | Deliverable and acceptance criteria | Depends on |
| --- | --- | --- |
| Kickoff | Identify users, scope, technical approach and owners | Known requirements and decisions |
| Review | Try the interactive preview or review sample inputs and outputs | First release scope |
| First working flow | {flow.replace('|', '&#124;') if flow else 'Exercise the core action through the actual entry point'} | Approved implementation scope |
| Independent QA | Report observed results, regression checks and remaining gaps | A runnable build |
""",
        "STATE.md": f"""# {name} · Status

Check existing deliverables and current behavior before resuming work.

## Current phase and owner

## Last verified build, entry point and evidence

## Open questions and blockers

## Next step and owner
""",
        "DECISIONS.md": f"""# {name} · Decision log

Date each product or engineering decision. Keep earlier entries and identify the releases affected by a scope change.

| Date | Decision and status | Rationale | Affected scope and releases |
| --- | --- | --- | --- |
""",
    }


def document_set(name, goal, flow, lang="zh"):
    if lang == "en":
        return english_documents(name, goal, flow)
    return {
        "PROJECT.md": f"""# {name} · 产品目标

## 目标

{goal or "待明确"}

## 使用者与场景

## 首版范围与不包含的功能

## 首条验收路径

{flow or "待明确"}

## 需求、页面清单和原型版本
""",
        "ROADMAP.md": f"""# {name} · 开发路线

建议先验证一条用户路径，按项目范围增减里程碑。

| 里程碑 | 交付与验收 | 依赖 |
| --- | --- | --- |
| 筹备 | 明确使用者、范围、技术方案与分工 | 已有资料和关键决定 |
| 体验评审 | 界面项目交互预览，其他项目核对输入输出 | 首版需求 |
| 首条业务路径 | {flow.replace('|', '&#124;') if flow else '使用真实入口检验核心操作'} | 已明确的实现范围 |
| 独立验收 | 实测结果、回归记录及待验证项 | 可运行版本 |
""",
        "STATE.md": f"""# {name} · 当前进度

本记录用于接续工作。首次接手时先核对已有产物和实际状态。

## 当前阶段和负责岗位

## 最近核验的版本、入口和证据

## 待决定事项与阻塞

## 下一步与接手人
""",
        "DECISIONS.md": f"""# {name} · 决策记录

按日期补充产品与技术决定。范围变更时写明受影响版本并保留旧记录。

| 日期 | 决定与状态 | 选择依据 | 影响范围与版本 |
| --- | --- | --- | --- |
""",
    }


def single_line(value, lang="zh"):
    if not value.isprintable() or not value.strip():
        raise argparse.ArgumentTypeError("Enter a single nonempty line." if lang == "en" else "请使用单行非空文本。")
    return value.strip()


def language_parser():
    # Read the language first so --lang en also works after --help.
    parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    parser.add_argument("--lang", choices=("en", "zh"), default="zh",
                        help="Output language (default zh)")
    return parser, parser.parse_known_args()[0].lang


def main():
    base, lang = language_parser()
    en = lang == "en"
    parser = argparse.ArgumentParser(parents=[base], allow_abbrev=False, description=(
        "Preview or add four Markdown records in an existing project." if en else
        "预览或补齐已存在项目的四份 Markdown 工作记录。"))
    def field(value):
        return single_line(value, lang)
    parser.add_argument("--project", type=Path, required=True, help="Existing project directory" if en else "已存在的项目根目录")
    parser.add_argument("--name", type=field, help="Display name (defaults to directory name)" if en else "显示名称，默认用目录名称")
    parser.add_argument("--goal", type=field, help="Project goal" if en else "已知目标")
    parser.add_argument("--flow", type=field, help="First acceptance scenario" if en else "首条验收路径")
    parser.add_argument("--apply", action="store_true", help="Add missing files (preview by default)" if en else "只写入缺失文件，默认仅预览")
    args = parser.parse_args()
    target = args.project.expanduser()
    if target.is_symlink() or not target.is_dir():
        parser.error("Choose an existing project directory without a symlink at its root." if en else
                     "请指定实际存在的项目目录，目标目录不能是符号链接。")
    target = target.resolve()
    if (target == target.parent or target == Path.home().resolve()
            or {".git", ".codex", ".agents"} & {p.casefold() for p in target.parts}):
        parser.error("Choose a project outside the filesystem root, home root and configuration folders." if en else
                     "请指定项目目录，不能是文件系统根、主目录或配置目录。")
    print("Project" if en else "目标目录", target)
    for key, body in document_set(args.name or target.name, args.goal, args.flow, lang).items():
        path = target / key
        if path.is_symlink() or path.exists():
            print("Kept" if en else "保留", key)
        elif not args.apply:
            print("Would add" if en else "拟新增", key)
        else:
            try:
                with path.open("x", encoding="utf-8") as output:
                    output.write(body)
            except FileExistsError:
                print("Kept" if en else "保留", key)
            else:
                print("Added" if en else "已新增", key)


if __name__ == "__main__":
    main()
