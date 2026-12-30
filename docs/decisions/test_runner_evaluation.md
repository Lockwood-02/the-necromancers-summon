# Task 0C test runner evaluation

**Status** · GUT 9.7.1 approved by the owner and adopted after Linux verification. The owner accepted Task 0C on `feature/phase-0c-test-runner-evaluation`.

**Decision** · GUT 9.7.1 supplies a tagged release, a direct headless command, and JUnit XML. Its GDScript fixtures cover the current startup scene with a small API. GdUnit4 is also viable on Windows. Its fluent assertions and HTML diagnostics are useful, and its stable release requires an explicit headless override. The development revision that lists Godot 4.8 compatibility is unreleased.

The initial addon trials ran in separate copies of Task 0B and used one addon per copy. The adopted `addons/gut/` directory comes from the pinned source revision below and includes its MIT license and bundled font licenses. Godot 4.8 added its default texture import settings to 13 addon sidecars. The project-authored changes passed `git diff --check`. The full diff reports whitespace already present in the upstream addon. The Windows and Linux editor builds both reported Godot `4.8.stable.official.6b1d9928d` Standard.

## Versions and tradeoffs

| Candidate | Pin | Typed fixtures and diagnostics | Setup and upstream support |
|---|---|---|---|
| GUT 9.7.1 | [`aeb5d4f3f7f0a6c9b5e178876d6c99b791fda605`](https://github.com/bitwes/Gut/tree/aeb5d4f3f7f0a6c9b5e178876d6c99b791fda605) | `GutTest`, `before_each`, `add_child_autofree`, and direct assertions. Console summary and optional JUnit XML. | The stable version table lists 4.7.x. This evaluation verified the checks on 4.8-stable on Windows and Linux. [Upstream version table](https://github.com/bitwes/Gut#version-links) |
| GdUnit4 6.2.3 | [`f2e4f8679ebd28e27ef523a4fb7b09e8337bfce9`](https://github.com/godot-gdunit-labs/gdUnit4/tree/f2e4f8679ebd28e27ef523a4fb7b09e8337bfce9) | `GdUnitTestSuite`, `before_test`, `auto_free`, and type-specific fluent assertions. Console, HTML, and JUnit reports. | Copy `addons/gdUnit4` and pass `--ignoreHeadlessMode` for the stable release. Its compatibility table lists versions through 4.7.1. [Upstream compatibility table](https://github.com/godot-gdunit-labs/gdUnit4#supported-godot-versions) |
| GdUnit4 7.0.0 development | [`264f025235efb8e77024795fb555132c32291890`](https://github.com/godot-gdunit-labs/gdUnit4/tree/264f025235efb8e77024795fb555132c32291890) | Reused the 6.2.3 fixture and produced the same report types. | The development branch lists 4.8 and its CLI accepted `--headless` directly. [Upstream compatibility table](https://github.com/godot-gdunit-labs/gdUnit4#supported-godot-versions) |

Both addons carry MIT licenses in their addon directories. Their GDScript CLIs ran on Godot Standard with editor plugins disabled. [GUT license](https://github.com/bitwes/Gut/blob/aeb5d4f3f7f0a6c9b5e178876d6c99b791fda605/addons/gut/LICENSE.md) · [GdUnit4 license](https://github.com/godot-gdunit-labs/gdUnit4/blob/f2e4f8679ebd28e27ef523a4fb7b09e8337bfce9/addons/gdUnit4/LICENSE)

## Observed results on Windows

Each addon imported cleanly and ran the same two cases. One checked the configured main scene. The other instantiated the real startup scene and checked the Quit button label and signal connection. Each deliberate failure changed the label to `Exit` in the disposable scene, leaving one case passing.

| Runner | Clean run | Deliberate failure | Empty test directory |
|---|---|---|---|
| GUT 9.7.1 | Exit `0`, 2 passed | Exit `1`, 1 passed and 1 failed | Exit `0`, empty JUnit report |
| GdUnit4 6.2.3 | Exit `0`, 2 passed | Exit `100`, 1 passed and 1 failed | Exit `0`, no JUnit report |
| GdUnit4 7.0.0 development | Exit `0`, 2 passed | Exit `100`, 1 passed and 1 failed | Exit `0`, no JUnit report |
| Interim native startup checks | Exit `0`, 2 passed | Exit `1`, 1 passed and 1 failed | Fixed suite of two checks |

The addon pass and fail counts matched their JUnit reports. After adoption, the repository reimported on Windows and the documented GUT command again reported two passing tests and exit `0`. GdUnit4 6.2.3 exited `103` before running tests when the headless override was omitted. All three addon runners returned success for zero tests. Review a fresh report and require a positive testcase count when interpreting an exit `0`. The native suite also returned `1` when the main-scene setting was cleared in a separate trial.

## GUT verification on Linux

The Linux run used Debian 13.8 x86-64 in an isolated QEMU guest. The initial cloud image lacked Fontconfig. With Debian's Fontconfig libraries available in the guest, headless import completed with exit `0` and the GUT results matched the Windows trial. GdUnit4 was evaluated on Windows.

| Linux run | Test count | Failures | Exit |
|---|---:|---:|---:|
| Startup suite | 2 | 0 | `0` |
| Quit label changed to `Exit` in a disposable copy | 2 | 1 | `1` |

Both Linux counts came from the generated JUnit reports. The startup fixture and addon used by the Linux trial are the ones now in the repository.

## Reproduce the adopted checks

From the repository root, use the pinned editor and run the GUT suite. [Startup test source](../../tests/integration/test_startup.gd)

```sh
godot --headless --path . --import
godot --headless --path . --script res://addons/gut/gut_cmdln.gd -gdir=res://tests -ginclude_subdirs -gexit -gjunit_xml_file=res://.godot/gut-results.xml
```

For the deliberate failure, run the same commands in a disposable copy with `text = "Quit"` changed to `text = "Exit"` in `ui/startup/startup.tscn`. Check that the fresh report contains two cases and one failure, and that GUT exits `1`.

## Reproduce the GdUnit4 comparison

For each GdUnit4 trial, create a disposable copy with `project.godot` and `ui/startup/`. Copy `addons/gdUnit4` from the pinned source and save the fixture below as `tests/integration/test_startup.gd`. Import each copy with `godot --headless --path . --import` and run the command for that version.

```sh
# GdUnit4 6.2.3
godot --headless --path . --quit-after 6000 --script res://addons/gdUnit4/bin/GdUnitCmdTool.gd -a res://tests/integration/test_startup.gd -rd res://.godot/reports --ignoreHeadlessMode

# GdUnit4 7.0.0 development
godot --headless --path . --quit-after 6000 --script res://addons/gdUnit4/bin/GdUnitCmdTool.gd -a res://tests/integration/test_startup.gd -rd res://.godot/reports
```

For the zero-test check, point the runner at an empty test directory. Use `-gdir=res://tests/empty` for GUT or `-a res://tests/empty` for GdUnit4.

### GdUnit4 fixture

```gdscript
extends GdUnitTestSuite

const STARTUP_SCENE: PackedScene = preload("res://ui/startup/startup.tscn")

var _startup: CenterContainer


func before_test() -> void:
	_startup = auto_free(STARTUP_SCENE.instantiate()) as CenterContainer
	add_child(_startup)


func test_main_scene_is_startup() -> void:
	assert_str(ProjectSettings.get_setting("application/run/main_scene")).is_equal(STARTUP_SCENE.resource_path)


func test_startup_quit_button() -> void:
	var button := _startup.get_node_or_null("Content/Quit") as Button
	assert_object(button).is_not_null()
	if button != null:
		assert_str(button.text).is_equal("Quit")
		assert_bool(button.pressed.is_connected(Callable(_startup, "_on_quit_pressed"))).is_true()
```
