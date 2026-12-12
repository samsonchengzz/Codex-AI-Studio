#!/usr/bin/env python3
"""Install project-scoped Studio files, offline. Preview by default."""
import argparse
from contextlib import contextmanager
import os
from pathlib import Path
import stat
import sys

ROOT = Path(__file__).resolve().parent
SKILL = Path("skills/software-project-launcher")
JOBS = ("software-project-lead", "software-product-manager", "software-architect",
        "software-team-builder")
FILES = (
    "SKILL.md", "agents/openai.yaml", "assets/team-templates/roles.json",
    "assets/team-templates/setup_team.py", "assets/team-templates/USAGE.md",
    "scripts/init_project.py", "scripts/launch.py", "scripts/team_status.py",
    "references/desktop-launch.md", "references/frameworks.md",
    *("references/" + name + ".md" for name in JOBS),
)


def sources():
    # A fixed list avoids picking up generated files, credentials and unrelated skills.
    paths = [Path("agents", name + ".toml") for name in JOBS] + [SKILL / f for f in FILES]
    for rel in paths:
        src = ROOT / rel
        if src.resolve() != src or not src.is_file():
            raise ValueError(f"Missing or linked source file: {rel}")
        dest = Path(".codex" if rel.parts[0] == "agents" else ".agents") / rel
        yield dest, src.read_bytes()


@contextmanager
def directory(path, create=False):
    # Traverse relative to directory descriptors, rejecting swapped symlinks.
    flags = os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW
    fd = os.open(path.anchor, flags)
    try:
        for part in path.parts[1:]:
            try:
                nxt = os.open(part, flags, dir_fd=fd)
            except FileNotFoundError:
                if not create:
                    yield None
                    return
                os.mkdir(part, 0o755, dir_fd=fd)
                nxt = os.open(part, flags, dir_fd=fd)
            os.close(fd)
            fd = nxt
        yield fd
    finally:
        os.close(fd)


def missing(path, content):
    with directory(path.parent) as fd:
        if fd is None:
            return True
        try:
            info = os.stat(path.name, dir_fd=fd, follow_symlinks=False)
        except FileNotFoundError:
            return True
        if stat.S_ISREG(info.st_mode) and info.st_size == len(content):
            src = os.open(path.name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=fd)
            with os.fdopen(src, "rb") as f:
                if f.read(len(content) + 1) == content:
                    return False
        raise ValueError(f"Conflict: {path}. Keep your edits and choose another target or merge manually.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True, type=Path, help="Studio workspace, new or existing")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--apply", action="store_true", help="Create missing files without overwriting")
    group.add_argument("--check", action="store_true", help="Verify all installed files against this release")
    args = parser.parse_args()
    if os.name != "posix" or sys.version_info < (3, 9):
        parser.error("Use Python 3.9+ on a POSIX system. The first target platform is macOS.")
    path = args.target.expanduser()
    if path.is_symlink() or ".." in path.parts:
        parser.error("Choose a workspace directory without a symlink target or '..'.")
    root = path.resolve()
    if (root in (Path.home().resolve(), Path(root.anchor)) or
            set(root.parts) & {".codex", ".agents", ".git"} or
            (root.exists() and not root.is_dir())):
        parser.error("Choose a workspace, not a home, system root, config folder or file.")
    print(f"Studio · {root}")
    jobs = dict(sources())
    todo = [rel for rel, data in jobs.items() if missing(root / rel, data)]
    if args.check:
        if todo:
            raise ValueError("Missing files: " + ", ".join(map(str, todo)))
        print(f"OK · {len(jobs)} files verified. Chat status is separate.")
        return
    for rel in todo:
        print("+", rel)
    if not args.apply:
        print(f"Preview · {len(todo)} new files. No writes. Use --apply to install.")
        return
    for rel in todo:
        dst = root / rel
        with directory(dst.parent, create=True) as fd:
            new = os.open(dst.name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                          0o644, dir_fd=fd)
            with os.fdopen(new, "wb") as f:
                f.write(jobs[rel])
    print(f"Installed · {len(todo)} new, {len(jobs) - len(todo)} unchanged.")
    print("Open this workspace in Codex. Start with $software-project-launcher.")
    print("No chats were created. See INSTALL.md for desktop and manual start options.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError) as exc:
        sys.exit(f"Studio · stopped. {exc}")
