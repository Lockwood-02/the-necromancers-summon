"""Exercise the CI entry point against disposable Godot projects."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


REPOSITORY = Path(__file__).resolve().parents[2]


class ValidationGateTests(unittest.TestCase):
    def setUp(self) -> None:
        scratch = tempfile.TemporaryDirectory(prefix="godot-validation-")
        self.addCleanup(scratch.cleanup)
        self.project = Path(scratch.name) / "project"
        self.project.mkdir()
        self.env = os.environ.copy()
        for variable in ("APPDATA", "XDG_DATA_HOME", "XDG_CONFIG_HOME", "XDG_CACHE_HOME"):
            isolated = Path(scratch.name) / variable.lower()
            isolated.mkdir()
            self.env[variable] = str(isolated)

        shutil.copytree(REPOSITORY / "addons/gut", self.project / "addons/gut")
        scripts = self.project / "scripts"
        scripts.mkdir()
        shutil.copyfile(REPOSITORY / "scripts/validate_project.py", scripts / "validate_project.py")
        self.write(
            "project.godot",
            'config_version=5\n\n[application]\nconfig/name="Task 0D Validation Fixture"\n'
            'run/main_scene="res://main.tscn"\n\n[rendering]\n'
            'renderer/rendering_method="gl_compatibility"\n',
        )
        self.write("main.tscn", '[gd_scene format=3]\n\n[node name="Main" type="Node"]\n')
        (self.project / "tests").mkdir()

    def write(self, path: str, content: str) -> None:
        target = self.project / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8", newline="\n")

    def write_test(self, assertion: str) -> None:
        self.write(
            "tests/test_fixture.gd",
            f"extends GutTest\n\nfunc test_fixture() -> void:\n\t{assertion}\n",
        )

    def run_validator(self) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(self.project / "scripts/validate_project.py")],
            cwd=self.project,
            env=self.env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf-8",
            errors="replace",
            timeout=120,
        )

    def test_success_requires_a_passing_test(self) -> None:
        self.write_test("assert_true(true)")
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("GUT results: 1 passed, 0 failed, 0 skipped.", result.stdout)

    def test_import_errors_are_rejected(self) -> None:
        self.write_test("assert_true(true)")
        with (self.project / "project.godot").open("a", encoding="utf-8", newline="\n") as settings:
            settings.write('\n[editor_plugins]\n\nenabled=PackedStringArray("res://addons/broken/plugin.cfg")\n')
        self.write("addons/broken/plugin.cfg", '[plugin]\nname="Broken fixture"\nscript="plugin.gd"\n')
        self.write(
            "addons/broken/plugin.gd",
            '@tool\nextends EditorPlugin\n\nfunc _enter_tree() -> void:\n\tvar invalid: int = "not an integer"\n',
        )
        result = self.run_validator()
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("Validation failed: Headless import reported engine errors (exit 0).", result.stdout)
        self.assertNotIn("== Startup smoke ==", result.stdout)
        self.assertNotIn("== GUT tests ==", result.stdout)

    def test_failed_tests_are_rejected(self) -> None:
        self.write_test("assert_true(false)")
        result = self.run_validator()
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("Validation failed: GUT tests exited with status 1.", result.stdout)

    def test_zero_tests_are_rejected_with_a_stale_passing_report_present(self) -> None:
        self.write(
            ".godot/validation/run-previous/gut-results.xml",
            '<testsuite tests="1"><testcase name="old_pass"/></testsuite>',
        )
        result = self.run_validator()
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("GUT results: 0 passed, 0 failed, 0 skipped.", result.stdout)
        self.assertIn("Validation failed: GUT discovered zero executed tests.", result.stdout)
