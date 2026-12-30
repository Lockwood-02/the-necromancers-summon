"""Run the same headless Godot validation locally and in CI."""

import configparser
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET


GODOT_BUILD = "4.8.stable.official.6b1d9928d"
GUT_VERSION = "9.7.1"
ANSI_ESCAPE = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]")
ENGINE_ERROR = re.compile(r"^\s*(?:(?:SCRIPT )?ERROR:|Failed to bind socket)", re.MULTILINE)


class ValidationError(Exception):
    pass


def run_step(label: str, command: list[str], project: Path, log: Path) -> str:
    print(f"== {label} ==", flush=True)
    result = subprocess.run(
        command,
        cwd=project,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        encoding="utf-8",
        errors="replace",
        timeout=180,
    )
    output = ANSI_ESCAPE.sub("", result.stdout)
    log.write_text(output, encoding="utf-8")
    print(output, end="" if output.endswith("\n") else "\n", flush=True)
    if ENGINE_ERROR.search(output):
        raise ValidationError(f"{label} reported engine errors (exit {result.returncode}).")
    if result.returncode != 0:
        raise ValidationError(f"{label} exited with status {result.returncode}.")
    return output


def check_report(report: Path) -> None:
    if not report.is_file():
        raise ValidationError("GUT did not produce a fresh JUnit report.")
    try:
        root = ET.parse(report).getroot()
    except ET.ParseError as error:
        raise ValidationError(f"GUT produced an invalid JUnit report: {error}.") from error
    if root.tag not in {"testsuite", "testsuites"}:
        raise ValidationError("GUT report has an unexpected JUnit root element.")

    cases = root.findall(".//testcase")
    skipped = sum(case.find("skipped") is not None for case in cases)
    failed = sum(
        case.find("failure") is not None or case.find("error") is not None for case in cases
    )
    passed = len(cases) - skipped - failed
    print(f"GUT results: {passed} passed, {failed} failed, {skipped} skipped.")
    if failed:
        raise ValidationError("GUT reported failed tests in JUnit.")
    if passed == 0:
        raise ValidationError("GUT discovered zero executed tests.")


def validate_project(project: Path, godot: str) -> None:
    if not (project / "project.godot").is_file():
        raise ValidationError(f"Missing project.godot in {project}.")

    addon = configparser.ConfigParser(interpolation=None)
    addon.read(project / "addons/gut/plugin.cfg", encoding="utf-8")
    installed_gut = addon.get("plugin", "version", fallback="").strip('"')
    if installed_gut != GUT_VERSION:
        raise ValidationError(f"Expected GUT {GUT_VERSION}, found {installed_gut or 'no GUT'}.")

    artifacts = project / ".godot/validation"
    artifacts.mkdir(parents=True, exist_ok=True)
    run = Path(tempfile.mkdtemp(prefix="run-", dir=artifacts))
    print(f"Validation artifacts: {run}", flush=True)

    version = run_step("Godot version", [godot, "--version"], project, run / "version.log")
    if version.strip() != GODOT_BUILD:
        raise ValidationError(f"Expected Godot {GODOT_BUILD}, found {version.strip()}.")

    headless = [godot, "--headless", "--path", str(project)]
    run_step("Headless import", [*headless, "--import"], project, run / "import.log")
    run_step(
        "Startup smoke",
        [*headless, "--quit-after", "10", "--log-file", str(run / "startup-engine.log")],
        project,
        run / "startup.log",
    )

    report = run / "gut-results.xml"
    report_resource = report.relative_to(project).as_posix()
    run_step(
        "GUT tests",
        [
            *headless,
            "--log-file", str(run / "gut-engine.log"),
            "--script", "res://addons/gut/gut_cmdln.gd",
            "-gdir=res://tests", "-ginclude_subdirs", "-gexit",
            f"-gjunit_xml_file=res://{report_resource}",
        ],
        project,
        run / "gut.log",
    )
    check_report(report)


if __name__ == "__main__":
    try:
        validate_project(Path(__file__).resolve().parents[1], os.environ.get("GODOT_EXE", "godot"))
    except (ValidationError, OSError, subprocess.TimeoutExpired, configparser.Error) as error:
        print(f"Validation failed: {error}", file=sys.stderr, flush=True)
        sys.exit(1)
