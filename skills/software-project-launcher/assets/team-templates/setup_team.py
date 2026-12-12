#!/usr/bin/env python3
"""Preview or add selected project-local role/skill pairs on macOS or Linux."""

import argparse
from contextlib import contextmanager
import json
import os
from pathlib import Path
import stat
import sys


def render(role, spec):
    name = f"dev-{role}"
    title, scope = spec["title"], spec["scope"]
    skill_path = Path(".agents", "skills", name, "SKILL.md")
    role_path = Path(".codex", "agents", f"{name}.toml")
    job = (
        f"你是本项目的{title}。{scope}直接承担本岗工作，先读取项目根目录下的 "
        f"{skill_path.as_posix()}，遵守项目协作规则。不要重复创建同名聊天。"
    )
    fields = dict(name=name, description=f"{title}。{scope}", developer_instructions=job)
    config = "".join(f"{k} = {json.dumps(v, ensure_ascii=False)}\n" for k, v in fields.items())
    skill = (
        f"---\nname: {name}\ndescription: {json.dumps(scope, ensure_ascii=False)}\n---\n\n"
        f"# {title}\n\n"
        "从当前项目的规则、已确认需求和最新交接开始。选择题一次一题，优先点击。"
        "按分工写自己的文件，保留他人的修改。区分演示、真实运行和未验证事项。\n\n"
        + "\n\n".join(spec["steps"]) + "\n"
    )
    return {skill_path: skill.encode(), role_path: config.encode()}


@contextmanager
def parent_fd(root, path, create):
    """Stay below the selected root, never traversing symlinked config folders."""
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    fd = os.open(root, flags)
    try:
        for part in path.parent.parts:
            try:
                child = os.open(part, flags, dir_fd=fd)
            except FileNotFoundError:
                if not create:
                    yield None
                    return
                os.mkdir(part, mode=0o755, dir_fd=fd)
                child = os.open(part, flags, dir_fd=fd)
            os.close(fd)
            fd = child
        yield fd
    finally:
        os.close(fd)


def missing(root, path, expected):
    with parent_fd(root, path, False) as fd:
        if fd is None:
            return True
        try:
            info = os.stat(path.name, dir_fd=fd, follow_symlinks=False)
        except FileNotFoundError:
            return True
        if stat.S_ISREG(info.st_mode) and info.st_size == len(expected):
            existing = os.open(path.name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=fd)
            with os.fdopen(existing, "rb") as src:
                if src.read(len(expected) + 1) == expected:
                    return False
        raise ValueError(f"{path} 已存在且有差异，或不是普通文件。请核对已有岗位。")


def main():
    specs = json.loads(Path(__file__).with_name("roles.json").read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(description="按需生成项目岗位，默认只预览。")
    parser.add_argument("--project", type=Path, required=True, help="已存在的目标项目目录")
    parser.add_argument("--roles", nargs="+", required=True, choices=tuple(specs))
    parser.add_argument("--apply", action="store_true", help="仅新建缺少的文件")
    args = parser.parse_args()
    if os.name != "posix":
        parser.error("此工具使用 POSIX 目录保护，请在 macOS 或 Linux 运行。")
    root = args.project.expanduser()
    if root.is_symlink() or not root.is_dir():
        parser.error("请选择实际存在的项目目录，不接受符号链接作为项目根目录。")
    root = root.resolve(strict=True)
    if root in (Path(root.anchor), Path.home().resolve()) or {".codex", ".agents", ".git"} & {part.casefold() for part in root.parts}:
        parser.error("目标应为项目目录，不能是文件系统根目录、用户主目录或工具配置目录。")
    print("写入项目" if args.apply else "预览项目", root)
    pending = {}
    for role in dict.fromkeys(args.roles):
        if not role.isascii() or not role.isalpha() or not role.islower():
            parser.error("岗位标识只能包含小写英文字母。")
        for path, content in render(role, specs[role]).items():
            if missing(root, path, content):
                pending[path] = content
                print("计划新增", path)
            else:
                print("一致，保留", path)
    if not args.apply:
        print("仅预览，未写入。")
        return
    for path, content in pending.items():
        with parent_fd(root, path, True) as fd:
            new = os.open(path.name, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW,
                          0o644, dir_fd=fd)
            with os.fdopen(new, "wb") as dst:
                dst.write(content)
        print("已新增", path)
    print(f"新增 {len(pending)} 个文件。需要聊天时请另行核对和授权。")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(f"停止生成，请检查目标目录和上方的新增记录。{exc}")
