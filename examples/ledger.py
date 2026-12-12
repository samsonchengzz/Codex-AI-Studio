"""Run the PocketLedger example against the installed launcher, entirely locally."""

import argparse
import json
from pathlib import Path
import subprocess
import sys


REPO = Path(__file__).resolve().parents[1]
BRIEFS = {
    "en": {
        "audience": "One person tracking daily expenses offline on one device.",
        "goal": "Record an expense and see today's total immediately.",
        "scope": "Add CNY expenses and show today's entries and total. Defer accounts, sync, categories and charts.",
        "flow": "Start empty. Enter 12.50 and 7.80 CNY. Reload to see two entries and 20.30 CNY. Reject -1.00 without changing the total.",
        "architecture": "Consider browser storage and integer cents for calculations.",
        "pending": "The user needs to review a clickable prototype before authorizing implementation.",
    },
    "zh": {
        "audience": "个人在一台设备上离线记录每天的开销。",
        "goal": "记下一笔支出，立即看到今天的合计。",
        "scope": "添加人民币支出，显示当天明细和合计。暂不做账户、同步、分类或图表。",
        "flow": "从空账本依次记入 12.50 元和 7.80 元。刷新后仍有两笔，合计 20.30 元。拒绝 -1.00 元，合计不变。",
        "architecture": "建议在本机浏览器中存储，以整数分计算金额。",
        "pending": "等待用户评审可点击原型并决定是否开始正式实现。",
    },
}


def run(script, *args):
    subprocess.run([sys.executable, "-B", str(script), *args], check=True)


def verify(project, brief):
    plan = json.loads((project / "team/launch.json").read_text(encoding="utf-8"))
    if plan["brief"] != brief or plan["roles"] != ["fullstack", "qa", "lead"]:
        raise ValueError("The generated brief or team differs from the example.")
    for key, filename in (("flow", "PROJECT.md"), ("pending", "STATE.md"),
                          ("architecture", "DECISIONS.md")):
        if brief[key] not in (project / filename).read_text(encoding="utf-8"):
            raise ValueError(f"Missing {key} in {filename}")
    for role in plan["roles"]:
        for path in (f".codex/agents/dev-{role}.toml", f".agents/skills/dev-{role}/SKILL.md"):
            if not (project / path).is_file():
                raise ValueError(f"Missing {path}")
    files = {p.relative_to(project): (p.stat().st_mtime_ns, p.read_bytes())
             for p in project.rglob("*") if p.is_file() and not p.is_symlink()}
    if len(files) != 13:
        raise ValueError(f"Expected 13 project files, found {len(files)}.")
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="New or empty demo directory outside this checkout")
    parser.add_argument("--lang", choices=BRIEFS, default="en",
                        help="Project language (default: en). Use zh for Chinese.")
    args = parser.parse_args()
    requested = args.root.expanduser()
    root = requested.resolve()
    if (requested.is_symlink() or root == REPO or REPO in root.parents
            or (root.exists() and (not root.is_dir() or any(root.iterdir())))):
        parser.error("Choose a new or empty directory outside this checkout.")
    root.mkdir(mode=0o700, exist_ok=True)
    studio = root / "Studio"
    project = root / "PocketLedger"
    run(REPO / "install.py", "--target", studio, "--apply")
    launcher = studio / ".agents/skills/software-project-launcher/scripts/launch.py"
    brief = BRIEFS[args.lang]
    options = ["--project", project, "--lang", args.lang, "--roles", "fullstack", "qa"]
    for key, value in brief.items():
        options.extend(["--" + key, value])
    run(launcher, *options)
    if project.exists():
        raise ValueError("Preview unexpectedly created a project.")
    run(launcher, *options, "--apply")
    before = verify(project, brief)
    run(launcher, *options, "--apply")
    if verify(project, brief) != before:
        raise ValueError("A second launch changed project files.")
    print("PASS · All 13 project files and their timestamps stayed unchanged on the second run.")
    print("fullstack + qa + lead ·", project / "PROJECT.md")
    print("Verified project files only. No desktop chats were created.")
    if args.lang == "zh":
        print("通过 · 再次生成后，13 份项目文件的内容和修改时间均未改变。")
        print("本次仅检查项目文件，未创建桌面聊天。")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        sys.exit(f"PocketLedger — {exc}")
