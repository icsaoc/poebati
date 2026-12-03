import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
REFERENCES = ("ontologie.md", "scenariuri.md", "vorbular.md")


class InstallersTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory(prefix="poebati test ")
        self.addCleanup(scratch.cleanup)
        self.scratch = Path(scratch.name)
        self.repo = self.scratch / "local clone"
        shutil.copytree(ROOT, self.repo, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        self.env = {**os.environ, "HOME": str(self.scratch)}
        for key in ("CODEX_DIR", "CODEX_HOME", "CLAUDE_DIR", "RAW"):
            self.env.pop(key, None)

    def run_installer(self, script, *args, env=None, from_url=False, check=True):
        command = ["bash", str(self.repo / script), *args]
        stdin = None
        if from_url:
            command = ["bash", "-s", "--", *args]
            stdin = (self.repo / script).read_text(encoding="utf-8")
            env = {**(env or {}), "RAW": self.repo.as_uri()}
        result = subprocess.run(
            command, cwd=self.scratch, env={**self.env, **(env or {})},
            input=stdin, capture_output=True, text=True, encoding="utf-8",
        )
        if check and result.returncode:
            self.fail(f"{script} exited with {result.returncode}\n{result.stdout}{result.stderr}")
        return result

    def write_json(self, path, data):
        path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    def assert_references(self, installed):
        for name in REFERENCES:
            source = self.repo / "skills" / "poebati" / "references" / name
            self.assertEqual((installed / name).read_bytes(), source.read_bytes())

    def test_codex_fresh_install_and_hook_output(self):
        self.run_installer("install-codex.sh")
        profile = self.scratch / ".codex"
        self.assertEqual(
            (profile / "AGENTS.md").read_text(encoding="utf-8").rstrip("\n"),
            (self.repo / "codex" / "AGENTS-poebati.md").read_text(encoding="utf-8").rstrip("\n"),
        )
        self.assert_references(profile / "poebati" / "references")
        config = json.loads((profile / "hooks.json").read_text(encoding="utf-8"))
        command = config["hooks"]["UserPromptSubmit"][0]["hooks"][0]["command"]
        output = subprocess.check_output(["sh", "-c", command], env=self.env, text=True)
        event = json.loads(output)["hookSpecificOutput"]
        self.assertEqual(event["hookEventName"], "UserPromptSubmit")
        self.assertIn("Poebati", event["additionalContext"])

    def test_codex_reinstall_and_uninstall_preserve_other_settings(self):
        profile = self.scratch / "custom codex"
        profile.mkdir()
        env = {"CODEX_HOME": str(profile)}
        agents = profile / "AGENTS.md"
        hooks_path = profile / "hooks.json"
        user_text = "# Instrucțiuni proprii\n\nPăstrează diacriticele.\n"
        agents.write_text(user_text, encoding="utf-8")
        unrelated = {"type": "command", "command": "echo unrelated"}
        original = {"hooks": {"Stop": [{"hooks": [unrelated]}]}}
        self.write_json(hooks_path, original)

        self.run_installer("install-codex.sh", env=env)
        installed = json.loads(hooks_path.read_text(encoding="utf-8"))
        installed["hooks"]["UserPromptSubmit"][0]["hooks"].append(unrelated)
        self.write_json(hooks_path, installed)
        self.run_installer("install-codex.sh", env=env)
        self.assertEqual(json.loads(hooks_path.read_text(encoding="utf-8")), installed)
        self.assertEqual(agents.read_text(encoding="utf-8").count("<!-- poebati:start -->"), 1)

        self.run_installer("install-codex.sh", "--uninstall", env=env)
        self.run_installer("install-codex.sh", "--uninstall", env=env)
        original["hooks"]["UserPromptSubmit"] = [{"hooks": [unrelated]}]
        self.assertEqual(json.loads(hooks_path.read_text(encoding="utf-8")), original)
        self.assertEqual(agents.read_text(encoding="utf-8"), user_text)
        self.assert_references(profile / "poebati" / "references")

    def test_claude_upgrades_hook_in_path_with_spaces(self):
        profile = self.scratch / "custom claude"
        profile.mkdir()
        settings = profile / "settings.json"
        hook_path = profile / "hooks" / "style-reminder.sh"
        unrelated = {"type": "command", "command": "echo unrelated"}
        config = {
            "language": "română",
            "hooks": {"UserPromptSubmit": [{"hooks": [
                {"type": "command", "command": str(hook_path), "timeout": 4},
                unrelated,
            ]}]},
        }
        self.write_json(settings, config)

        env = {"CLAUDE_DIR": str(profile)}
        self.run_installer("install.sh", env=env)
        first = settings.read_bytes()
        self.run_installer("install.sh", env=env)
        self.assertEqual(settings.read_bytes(), first)
        self.assert_references(profile / "skills" / "poebati" / "references")

        installed = json.loads(first)
        self.assertEqual(installed["language"], "română")
        self.assertEqual(installed["outputStyle"], "Poebati")
        group, = installed["hooks"]["UserPromptSubmit"]
        hook, other = group["hooks"]
        self.assertEqual(other, unrelated)
        self.assertEqual(hook["timeout"], 4)
        output = subprocess.check_output(["sh", "-c", hook["command"]], env=self.env, text=True)
        self.assertIn("Poebati output style is active", output)

        installed["outputStyle"] = "Default"
        self.write_json(settings, installed)
        output = subprocess.check_output(["sh", "-c", hook["command"]], env=self.env, text=True)
        self.assertEqual(output, "")

    def test_url_installers_use_the_same_assets(self):
        self.run_installer("install-codex.sh", from_url=True)
        self.run_installer("install.sh", from_url=True)
        self.assert_references(self.scratch / ".codex" / "poebati" / "references")
        self.assert_references(self.scratch / ".claude" / "skills" / "poebati" / "references")

    def test_malformed_json_leaves_profile_unchanged(self):
        cases = (("install-codex.sh", ".codex", "hooks.json"), ("install.sh", ".claude", "settings.json"))
        for script, directory, filename in cases:
            with self.subTest(script=script):
                profile = self.scratch / directory
                profile.mkdir()
                settings = profile / filename
                settings.write_bytes(b"{ incomplete")
                result = self.run_installer(script, check=False)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(settings.read_bytes(), b"{ incomplete")
                self.assertEqual(list(profile.iterdir()), [settings])


if __name__ == "__main__":
    unittest.main()
