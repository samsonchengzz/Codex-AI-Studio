"""Match a native desktop inventory to one project and prepare missing chats."""
import argparse
import json
import os
from pathlib import Path
import stat
import sys
import uuid

sys.dont_write_bytecode = True
from launch import PLAN, ROLES, ENGLISH_ROLES, TEAM, encode, target

REGISTRY = "chat-agents.json"


def read_at(fd, name):
    if not stat.S_ISREG(os.stat(name, dir_fd=fd, follow_symlinks=False).st_mode):
        raise ValueError(f"拒绝读取非常规文件 {name}")
    with os.fdopen(os.open(name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=fd), "rb") as f:
        return json.load(f)


def same(path, root):
    return bool(path and Path(path).is_absolute() and Path(path).resolve() == root)


def project_id(snapshot, root):
    matches = [p for p in snapshot["projects"] if p.get("hostId") == "local"
               and p.get("projectKind") == "local" and same(p.get("path"), root)]
    if len(matches) != 1 or not matches[0].get("projectId"):
        raise ValueError("主目录未唯一匹配本机侧栏项目。先检查注册结果，暂不建聊天。")
    if snapshot.get("complete") is not True:
        raise ValueError("请查完目标项目的活跃和归档聊天，并核对同职责的已有岗位。")
    return matches[0]["projectId"]


def prompt_for(root, role, lang="zh"):
    if lang == "en":
        title, scope = ENGLISH_ROLES[role]
        next_step = ("Confirm the team's responsibilities, the first milestone and the next decision."
                     if role == "lead" else "List your inputs, first deliverable and handoff partner.")
        return {"title": title, "prompt": (
            f"Act as the {title} on {root.name}. Work in English. {scope} "
            f"Verify that your workspace is {root}. Read AGENTS.md, .codex/agents/dev-{role}.toml, "
            f".agents/skills/dev-{role}/SKILL.md, PROJECT.md, STATE.md, DECISIONS.md and team/团队.md. "
            "Confirm the project, role, Skill path and acceptance test. "
            f"{next_step} Flag any missing evidence or unreadable files. "
            "This is a read-only handoff. Do not create chats, delegate or start implementation yet."
        )}
    title = ROLES[role]["title"]
    job = ("请核对全员分工，指出准备移交的首个里程碑和下一步。"
           if role == "lead" else "请指出你需要的输入、对接人和本岗首个可验收交付。")
    prompt = (
        f"这是「{root.name}」项目的「{title}」专用聊天。直接担任本岗，后续我用普通中文与你沟通。"
        f"先核对工作目录为 {root}，读取 AGENTS.md、.codex/agents/dev-{role}.toml、"
        f".agents/skills/dev-{role}/SKILL.md、PROJECT.md、STATE.md、DECISIONS.md 和 team/团队.md。"
        "本轮仅初始化。请简要回报项目名、岗位、实际读取的 Skill 路径和验收路径。"
        f"{job}如有文件不可读请指出，不编造状态。本轮不写文件、不派工、不创建聊天、不启动实现。"
    )
    return {"title": title, "prompt": prompt}


def request(root, pid, role, lang):
    return {"target": {"type": "project", "projectId": pid, "environment": {"type": "local"}},
            **prompt_for(root, role, lang)}


def planned_roles(root, plan):
    if plan.get("schema_version") != 1 or plan.get("project") != str(root):
        raise ValueError("立项路径不匹配。")
    roles = plan["roles"]
    if (not isinstance(roles, list) or len(set(roles)) != len(roles)
            or not set(roles) <= ROLES.keys() or not {"lead", "qa"} <= set(roles)):
        raise ValueError("岗位清单不完整或有重复。")
    for role in roles:
        for rel in (f".agents/skills/dev-{role}/SKILL.md", f".codex/agents/dev-{role}.toml"):
            path = root / rel
            if not path.is_file() or path.resolve() != path:
                raise ValueError(f"{rel} 缺失或引用链接，请先核对岗位文件。")
    return roles


def reconcile(root, plan, old, snap):
    roles = planned_roles(root, plan)
    lang = plan.get("lang", "zh")
    pid = project_id(snap, root)
    if old and (old.get("source") != "software-project-launcher/v2" or
                old["project_id"] != pid or old["project"] != str(root)):
        raise ValueError("已有登记与本次项目不匹配，保留原件。")
    prior = {r["role"]: r for r in old.get("agents", [])}
    if old and (list(prior) != roles or len(old['agents']) != len(roles)):
        raise ValueError("岗位计划发生变化，请先核对历史登记。")
    threads = [t for t in snap["threads"] if t["hostId"] == "local" and t["projectId"] == pid]
    if any(not isinstance(t["id"], str) or not t["id"].strip()
           or type(t["archived"]) is not bool for t in threads):
        raise ValueError("聊天 ID 或归档标记缺失。")
    rows, missing, blocks, assigned = [], [], [], set()
    for role in roles:
        aliases = (ROLES[role]["title"], ENGLISH_ROLES[role][0])
        expected = aliases[1] if lang == "en" else aliases[0]
        skill = f".agents/skills/dev-{role}/SKILL.md"
        config = f".codex/agents/dev-{role}.toml"
        prev = prior.get(role, {})
        tid = prev.get("thread_id")
        candidates = [t for t in threads if (tid and t["id"] == tid) or t["title"] in aliases
                      or t.get("role") == role]
        if len(candidates) > 1 or (tid and (not candidates or candidates[0]["id"] != tid)):
            raise ValueError(f"{expected} 已有记录消失或有多条候选，请查清归属后再继续。")
        row = {"role": role, "title": expected, "config_path": config, "base_skill_path": skill,
               "thread_id": None, "status": "missing", "opened_in_app": False}
        if not candidates:
            missing.append(role)
        else:
            t = candidates[0]
            if t["id"] in assigned or t.get("role", role) != role:
                raise ValueError(f"{expected} 聊天岗位冲突。")
            assigned.add(t["id"])
            row.update(thread_id=t["id"], title=t["title"])
            if t["archived"] or not same(t.get("cwd"), root):
                row["status"] = "archived" if t["archived"] else "wrong_cwd"
                blocks.append(expected)
            else:
                opened = t.get("opened", prev.get("opened_in_app")) is True
                evidence = t.get("evidence", prev.get("initialization_evidence", ""))
                verified = t.get("role") == role or prev.get("status") == "ready"
                row.update(opened_in_app=opened, status="pending")
                if opened and verified and isinstance(evidence, str) and evidence.strip():
                    row.update(status="ready", initialization_evidence=evidence.strip())
        rows.append(row)
    ready = all(row["status"] == "ready" for row in rows)
    status = {"source": "software-project-launcher/v2", "project": str(root), "host_id": "local",
              "project_id": pid, "team_ready": ready, "agents": rows}
    jobs = [] if blocks else [request(root, pid, r, lang) for r in missing
                               if r != "lead" or all(x["status"] == "ready" for x in rows if x["role"] != "lead")]
    return {"registry": status, "blocked": blocks, "create_thread": jobs}


def main():
    p = argparse.ArgumentParser(description="核对桌面清单，生成待创建岗位的调用参数。脚本本身不操作聊天。")
    p.add_argument("--project", type=Path, required=True)
    p.add_argument("--snapshot", type=Path, help="来自桌面工具的精简 JSON，默认标准输入")
    p.add_argument("--manual", action="store_true", help="只列出各岗手动初始化提示词，不读取桌面快照或登记状态")
    p.add_argument("--apply", action="store_true", help="保存核验结果到项目的 team/chat-agents.json")
    a = p.parse_args()
    root = target(a.project)
    if a.manual and (a.snapshot or a.apply):
        p.error("--manual 仅读取立项计划，不能与 --snapshot 或 --apply 合用。")
    with TEAM["parent_fd"](root, PLAN, False) as fd:
        if fd is None:
            raise ValueError("项目没有立项记录。")
        plan = read_at(fd, PLAN.name)
        if a.manual:
            roles = planned_roles(root, plan)
            prompts = [dict(role=role, **prompt_for(root, role, plan.get("lang", "zh"))) for role in roles]
            print(json.dumps({"manual": prompts}, ensure_ascii=False, indent=2))
            return
        snapshot = json.loads(a.snapshot.read_text(encoding="utf-8")) if a.snapshot else json.load(sys.stdin)
        try:
            old = read_at(fd, REGISTRY)
            if not old:
                raise ValueError("已有登记文件为空，请核对。")
        except FileNotFoundError:
            old = {}
        result = reconcile(root, plan, old, snapshot)
        if a.apply and result["registry"] != old:
            name = ".chat-" + uuid.uuid4().hex + ".tmp"
            f = os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=fd)
            with os.fdopen(f, "wb") as out:
                out.write(encode(result["registry"]))
            os.replace(name, REGISTRY, src_dir_fd=fd, dst_dir_fd=fd)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        sys.exit(f"停止核对。请检查项目路径、聊天清单和初始化证据。{exc}")
