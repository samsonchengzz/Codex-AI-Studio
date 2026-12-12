"""Exercise the shipped CLIs in disposable workspaces, without a Codex account."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

try:
    import tomllib
except ImportError:  # Python 3.9–3.10 still exercise the file/path checks.
    tomllib = None


REPO = Path(__file__).resolve().parents[1]
SKILL = "software-project-launcher"
PREP = {"software-project-lead", "software-product-manager",
        "software-architect", "software-team-builder"}
ROLES = {"lead", "ui", "art", "fullstack", "frontend", "backend", "qa", "ops",
         "product", "architect", "database", "data", "model", "evaluation"}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def snapshot(root):
    """Detect partial installs, unexpected writes, and rewrites of equal content."""
    result = {}
    for path in root.rglob("*"):
        key = path.relative_to(root)
        if path.is_symlink():
            result[key] = ("link", os.readlink(path))
        elif path.is_file():
            result[key] = (path.stat().st_mtime_ns, path.read_bytes())
        else:
            result[key] = ("directory",)
    return result


@unittest.skipUnless(os.name == "posix", "Studio requires POSIX directory operations")
class Sandbox(unittest.TestCase):
    def setUp(self):
        sandbox = tempfile.TemporaryDirectory(prefix="studio-")
        self.addCleanup(sandbox.cleanup)
        self.base = Path(sandbox.name).resolve()
        self.workspace = self.base / "我的 Studio"
        self.skill = self.workspace / ".agents" / "skills" / SKILL
        self.project = self.base / "旅途 账本"

    def cli(self, script, *args, payload=None, ok=True):
        self.assertTrue(script.is_file(), script)
        result = subprocess.run(
            [sys.executable, "-B", str(script), *map(str, args)],
            cwd=self.base,
            env=dict(os.environ, HOME=str(self.base), PYTHONUTF8="1"),
            input="" if payload is None else json.dumps(payload),
            encoding="utf-8", capture_output=True, timeout=30,
        )
        message = f"{script.name} exited {result.returncode}\n{result.stdout}\n{result.stderr}"
        self.assertEqual(result.returncode == 0, ok, message)
        self.assertNotIn("Traceback (most recent call last)", result.stderr, message)
        return result.stdout

    def install(self, *options, ok=True):
        return self.cli(REPO / "install.py", "--target", self.workspace, *options, ok=ok)

    def launch(self, *roles, apply=True, ok=True):
        return self.cli(
            self.skill / "scripts/launch.py",
            "--project", self.project, "--goal", "记录旅行支出",
            "--audience", "个人旅行者", "--scope", "仅本地记账，暂不共享",
            "--flow", "录入 12 元并刷新，总计 12 元",
            "--architecture", "离线网页", "--pending", "导出格式待定",
            "--roles", *(roles or ("fullstack", "qa")),
            *(["--apply"] if apply else []), ok=ok,
        )


class InstallationTests(Sandbox):
    def test_preview_writes_nothing_then_install_and_repeat(self):
        self.install()
        self.assertFalse(self.workspace.exists())
        self.install("--apply")
        for name in PREP:
            config = self.workspace / ".codex/agents" / (name + ".toml")
            self.assertEqual(config.read_bytes(), (REPO / "agents" / config.name).read_bytes())
        self.assertTrue((self.skill / "SKILL.md").is_file())
        before = snapshot(self.base)
        self.install("--check")
        self.install("--apply")
        self.assertEqual(before, snapshot(self.base))

    def test_nonempty_workspace_keeps_local_instructions(self):
        self.workspace.mkdir()
        local = self.workspace / "AGENTS.md"
        local.write_text("Keep my instructions.", encoding="utf-8")
        self.install("--apply")
        self.install("--check")
        self.assertEqual(local.read_text(encoding="utf-8"), "Keep my instructions.")

    def test_preflight_conflict_does_not_partially_install(self):
        path = self.skill / "scripts/team_status.py"
        path.parent.mkdir(parents=True)
        path.write_text("# local changes", encoding="utf-8")
        before = snapshot(self.base)
        self.install("--apply", ok=False)
        self.install("--check", ok=False)
        self.assertEqual(before, snapshot(self.base))

    def test_check_detects_local_changes(self):
        self.install("--apply")
        (self.skill / "SKILL.md").write_text("Edited.", encoding="utf-8")
        before = snapshot(self.base)
        self.install("--check", ok=False)
        self.assertEqual(before, snapshot(self.base))

    def test_rejects_symlink_target(self):
        other = self.base / "other"
        other.mkdir()
        self.workspace.symlink_to(other, target_is_directory=True)
        before = snapshot(self.base)
        self.install("--apply", ok=False)
        self.assertEqual(before, snapshot(self.base))

    def test_rejects_symlink_inside_workspace(self):
        other = self.base / "other"
        other.mkdir()
        self.workspace.mkdir()
        (self.workspace / ".agents").symlink_to(other, target_is_directory=True)
        before = snapshot(self.base)
        self.install("--apply", ok=False)
        self.assertEqual(before, snapshot(self.base))


class ProjectTests(Sandbox):
    def setUp(self):
        super().setUp()
        self.install("--apply")

    def test_preview_generate_project_and_repeat(self):
        self.launch(apply=False)
        self.assertFalse(self.project.exists())
        self.launch("lead", "fullstack", "qa", "qa")
        plan = read_json(self.project / "team/launch.json")
        self.assertEqual(plan["project"], str(self.project))
        self.assertEqual(plan["roles"], ["fullstack", "qa", "lead"])
        for name in ("PROJECT.md", "STATE.md", "DECISIONS.md", "AGENTS.md",
                     "ROADMAP.md", "team/团队.md"):
            self.assertTrue((self.project / name).is_file(), name)
        self.assertIn(plan["brief"]["flow"], (self.project / "PROJECT.md").read_text("utf-8"))
        self.assertFalse((self.project / "team/chat-agents.json").exists())
        before = snapshot(self.project)
        self.launch()
        self.assertEqual(before, snapshot(self.project))

    def test_manual_prompts_are_read_only_and_do_not_invent_chat_ids(self):
        self.launch()
        script = self.skill / "scripts/team_status.py"
        before = snapshot(self.base)
        data = json.loads(self.cli(script, "--project", self.project, "--manual"))
        self.assertEqual(set(data), {"manual"})
        self.assertEqual([item["role"] for item in data["manual"]], ["fullstack", "qa", "lead"])
        for item in data["manual"]:
            self.assertEqual(set(item), {"role", "title", "prompt"})
            self.assertIn(f"dev-{item['role']}/SKILL.md", item["prompt"])
            self.assertIn(str(self.project), item["prompt"])
        self.cli(script, "--project", self.project, "--manual", "--apply", ok=False)
        self.assertEqual(before, snapshot(self.base))

    def test_english_project_and_prompts_follow_the_selected_language(self):
        project = self.base / "PocketLedger"
        launcher = self.skill / "scripts/launch.py"
        args = ["--project", project, "--lang", "en", "--goal", "Total expenses",
                "--audience", "Solo", "--scope", "Offline", "--flow", "Add 12 and 8, expect 20.",
                "--architecture", "Browser storage", "--roles", "fullstack", "qa"]
        self.cli(launcher, *args)
        self.assertFalse(project.exists())
        self.cli(launcher, *args, "--apply")
        self.assertEqual(read_json(project / "team/launch.json")["lang"], "en")
        self.assertIn("Add 12 and 8, expect 20.", (project / "PROJECT.md").read_text("utf-8"))
        before = snapshot(project)
        status = self.skill / "scripts/team_status.py"
        prompts = json.loads(self.cli(status, "--project", project, "--manual"))["manual"]
        self.assertEqual([p["title"] for p in prompts],
                         ["Full-stack engineer", "Independent QA tester", "Project lead"])
        self.assertTrue(all("Work in English" in p["prompt"] for p in prompts))
        payload = {"projects": [{"projectId": "demo", "hostId": "local",
                    "projectKind": "local", "path": str(project)}], "complete": True, "threads": []}
        jobs = json.loads(self.cli(status, "--project", project, payload=payload))["create_thread"]
        self.assertEqual([j["title"] for j in jobs], [p["title"] for p in prompts[:2]])
        self.cli(launcher, *args, "--apply")
        self.assertEqual(before, snapshot(project))

    def test_all_roles_have_matching_config_and_skill(self):
        specs = read_json(self.skill / "assets/team-templates/roles.json")
        self.assertEqual(set(specs), ROLES)
        self.launch(*sorted(ROLES))
        for role, spec in specs.items():
            with self.subTest(role=role):
                name = "dev-" + role
                relative = f".agents/skills/{name}/SKILL.md"
                body = (self.project / relative).read_text(encoding="utf-8")
                self.assertIn(f"name: {name}\n", body)
                self.assertIn(spec["title"], body)
                cfg = (self.project / ".codex/agents" / (name + ".toml")).read_text("utf-8")
                self.assertIn(relative, cfg)
                if tomllib:
                    doc = tomllib.loads(cfg)
                    self.assertEqual(doc["name"], name)
                    self.assertIn(relative, doc["developer_instructions"])

    def test_project_declines_foreign_directory(self):
        self.project.mkdir()
        (self.project / "notes.txt").write_text("Keep.", encoding="utf-8")
        before = snapshot(self.project)
        self.launch(ok=False)
        self.assertEqual(before, snapshot(self.project))

    def test_rerun_preserves_user_edits(self):
        self.launch()
        (self.project / "PROJECT.md").write_text("User edits", encoding="utf-8")
        before = snapshot(self.project)
        self.launch(ok=False)
        self.assertEqual(before, snapshot(self.project))

    def test_role_requirements(self):
        for only in ("qa", "fullstack", "unknown"):
            with self.subTest(only=only):
                self.launch(only, ok=False)
                self.assertFalse(self.project.exists())


class SimulatedDesktopTests(Sandbox):
    """Only inventory matching and request generation. No desktop is contacted."""

    def setUp(self):
        super().setUp()
        self.install("--apply")
        self.launch()
        self.registry = self.project / "team/chat-agents.json"
        self.meta = {"hostId": "local", "projectKind": "local",
                     "projectId": "sim-project", "path": str(self.project)}
        specs = read_json(self.skill / "assets/team-templates/roles.json")
        self.titles = {role: spec["title"] for role, spec in specs.items()}

    def chat(self, role, **overrides):
        return {
            "id": "sim-" + role, "role": role, "title": self.titles[role],
            "hostId": "local", "projectId": self.meta["projectId"],
            "cwd": str(self.project), "archived": False, "opened": True,
            "evidence": "Simulated receipt for " + role, **overrides,
        }

    def reconcile(self, *threads, apply=True, ok=True, **overrides):
        data = {"complete": True, "projects": [self.meta], "threads": threads, **overrides}
        before = snapshot(self.project)
        result = self.cli(
            self.skill / "scripts/team_status.py", "--project", self.project,
            *(["--apply"] if apply else []), payload=data, ok=ok,
        )
        if not (apply and ok):
            self.assertEqual(before, snapshot(self.project))
        if ok:
            report = json.loads(result)
            if apply:
                self.assertEqual(report["registry"], read_json(self.registry))
            return report

    def expect_jobs(self, report, *roles):
        jobs = report["create_thread"]
        self.assertEqual([j["title"] for j in jobs], [self.titles[r] for r in roles])
        for job in jobs:
            self.assertEqual(job["target"]["projectId"], self.meta["projectId"])
            self.assertIn(str(self.project), job["prompt"])

    def test_resume_then_handoff_without_duplicate_requests(self):
        initial = self.reconcile(apply=False)
        self.expect_jobs(initial, "fullstack", "qa")
        self.assertFalse(self.registry.exists())
        dev, qa, lead = (self.chat(role) for role in ("fullstack", "qa", "lead"))
        self.expect_jobs(self.reconcile(dev), "qa")
        self.expect_jobs(self.reconcile(dev, dict(qa, opened=False)))
        self.expect_jobs(self.reconcile(dev, qa), "lead")
        pending = self.reconcile(dev, qa, dict(lead, evidence=""))
        self.assertFalse(pending["registry"]["team_ready"])
        self.expect_jobs(pending)
        ready = self.reconcile(dev, qa, lead)
        self.assertTrue(ready["registry"]["team_ready"])
        self.expect_jobs(ready)
        before = snapshot(self.project)
        thin = [{k: v for k, v in t.items() if k not in {"role", "opened", "evidence"}}
                for t in (dev, qa, lead)]
        self.assertEqual(self.reconcile(*thin), ready)
        self.assertEqual(snapshot(self.project), before)

    def test_ambiguous_project_or_partial_inventory_rejected(self):
        for projects in ([], [self.meta, self.meta], [dict(self.meta, path=str(self.base))]):
            with self.subTest(projects=projects):
                self.reconcile(projects=projects, ok=False)
        self.reconcile(complete=False, ok=False)

    def test_archive_or_wrong_folder_blocks_creation(self):
        for change in ({"archived": True}, {"cwd": str(self.base)}):
            with self.subTest(change=change):
                report = self.reconcile(self.chat("qa", **change), apply=False)
                self.assertTrue(report["blocked"])
                self.assertFalse(report["registry"]["team_ready"])
                self.expect_jobs(report)

    def test_identity_conflicts_and_missing_prior_chat(self):
        dev = self.chat("fullstack")
        self.reconcile(dev, dict(dev, id="sim-duplicate"), ok=False)
        self.reconcile(dev, self.chat("qa", id=dev["id"]), ok=False)
        self.reconcile(dev)
        self.reconcile(ok=False)
        self.reconcile(dict(dev, id="sim-replacement"), ok=False)

    def test_cross_project_chat_ignored_and_renamed_chat_recognized(self):
        foreign = self.chat("qa", projectId="sim-other")
        renamed = self.chat("fullstack", title="我的开发岗")
        self.expect_jobs(self.reconcile(foreign, renamed), "qa")


if __name__ == "__main__":
    unittest.main()
