"""Installability rules for claude.ai, the Claude desktop app and Cowork.

Plugins added through Customize > Plugins are saved to the user's claude.ai
account. These tests keep every plugin in the shape that installs there, and
check that the per-plugin upload zips are valid. They do not contact claude.ai;
they encode the documented install rules plus the manifest shape proven by the
plugins that already install.
"""

import importlib.util
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGINS = sorted(p for p in ROOT.glob("pm-*") if (p / ".claude-plugin" / "plugin.json").is_file())
ALLOWED_MANIFEST_FIELDS = {"name", "version", "description", "author", "homepage", "license", "keywords"}
REQUIRED_MANIFEST_FIELDS = {"name", "version", "description", "author", "license"}


def load_builder():
    spec = importlib.util.spec_from_file_location("build_plugin_zips", ROOT / "scripts" / "build_plugin_zips.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestInstallableShape(unittest.TestCase):
    def test_plugins_found(self):
        self.assertEqual(len(PLUGINS), 14)

    def test_manifest_uses_common_fields_only(self):
        for plugin in PLUGINS:
            data = json.loads((plugin / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
            self.assertLessEqual(set(data), ALLOWED_MANIFEST_FIELDS, f"{plugin.name}: extra manifest fields {set(data) - ALLOWED_MANIFEST_FIELDS}")
            self.assertLessEqual(REQUIRED_MANIFEST_FIELDS, set(data), f"{plugin.name}: missing fields")
            self.assertEqual(data["name"], plugin.name)

    def test_no_top_level_bin(self):
        for plugin in PLUGINS:
            self.assertFalse((plugin / "bin").exists(), f"{plugin.name}: top-level bin/ blocks claude.ai and Cowork installs")

    def test_no_auto_loaded_mcp_or_user_config(self):
        for plugin in PLUGINS:
            self.assertFalse((plugin / ".mcp.json").exists(), f"{plugin.name}: ship MCP servers as opt-in connectors")
            manifest = (plugin / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
            self.assertNotIn("userConfig", manifest, plugin.name)
            self.assertNotIn("mcpServers", manifest, plugin.name)

    def test_marketplace_lists_every_plugin_with_same_entry_shape(self):
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        names = [p["name"] for p in market["plugins"]]
        self.assertEqual(sorted(names), [p.name for p in PLUGINS])
        shapes = {tuple(sorted(p.keys())) for p in market["plugins"]}
        self.assertEqual(len(shapes), 1, f"marketplace entries differ in shape: {shapes}")


class TestUploadZips(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.builder = load_builder()
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name)
        cls.exit_code = cls.builder.main(["--out", str(cls.out)])

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_builder_succeeds_for_all_plugins(self):
        self.assertEqual(self.exit_code, 0)
        self.assertEqual(sorted(p.stem for p in self.out.glob("*.zip")), [p.name for p in PLUGINS])

    def test_each_zip_has_one_manifest_in_one_top_level_folder(self):
        for plugin in PLUGINS:
            with zipfile.ZipFile(self.out / f"{plugin.name}.zip") as archive:
                names = archive.namelist()
                self.assertEqual({n.split("/", 1)[0] for n in names}, {plugin.name})
                manifests = [n for n in names if n.endswith(".claude-plugin/plugin.json")]
                self.assertEqual(manifests, [f"{plugin.name}/.claude-plugin/plugin.json"])
                self.assertLessEqual(len(names), 5000)
                self.assertFalse(any("__pycache__" in n or n.endswith(".pyc") for n in names), plugin.name)
                self.assertTrue(any(n.endswith("/SKILL.md") for n in names), plugin.name)
                json.loads(archive.read(manifests[0]))

    def test_zips_are_deterministic(self):
        with tempfile.TemporaryDirectory() as second:
            self.assertEqual(self.builder.main(["pm-strategy-consulting", "--out", second]), 0)
            first_bytes = (self.out / "pm-strategy-consulting.zip").read_bytes()
            second_bytes = (Path(second) / "pm-strategy-consulting.zip").read_bytes()
            self.assertEqual(first_bytes, second_bytes)

    def test_builder_rejects_top_level_bin(self):
        with tempfile.TemporaryDirectory() as tmp:
            plugin = Path(tmp) / "pm-bad"
            (plugin / ".claude-plugin").mkdir(parents=True)
            (plugin / ".claude-plugin" / "plugin.json").write_text(json.dumps({"name": "pm-bad"}), encoding="utf-8")
            (plugin / "bin").mkdir()
            (plugin / "bin" / "tool").write_text("echo hi", encoding="utf-8")
            problems = self.builder.check_package(plugin, self.builder.package_files(plugin))
            self.assertTrue(any("bin/" in p for p in problems))

    def test_release_workflow_attaches_zips(self):
        workflow = (ROOT / ".github" / "workflows" / "tag-on-merge.yml").read_text(encoding="utf-8")
        self.assertIn("scripts/build_plugin_zips.py", workflow)
        self.assertIn("gh release upload", workflow)


if __name__ == "__main__":
    unittest.main()
