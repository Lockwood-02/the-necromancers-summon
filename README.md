# The Necromancer's Summon

An offline first-person 3D action roguelite for Windows and Linux.

## Development prerequisites

- Git and the **Godot 4.8-stable Standard** editor. Use the matching **4.8-stable Standard** export templates. Both are available from the [official Godot release archive](https://godotengine.org/download/archive/4.8-stable/).
- Install the templates through **Editor → Manage Export Templates** and confirm `4.8.stable` is installed. The templates are needed for exports. The editor and headless import can run before they are installed.
- Project references are in `docs/`. [Game design](docs/GAME_DESIGN.md) · [Technical architecture](docs/TECHNICAL_ARCHITECTURE.md) · [Development roadmap](docs/DEVELOPMENT_ROADMAP.md)

## Preflight

Run these commands from the Git root, which contains `project.godot`. Use the pinned editor executable for `godot`. On Windows, use the accompanying `*_console.exe` for terminal output. If its path is configured in `GODOT_EXE`, replace `godot` with `& $env:GODOT_EXE` in PowerShell.

```sh
git rev-parse --show-toplevel
godot --version
godot --headless --path . --import
godot --editor --path .
```

The editor should open **The Necromancer's Summon**. Check **Project Settings → Physics → 3D → Physics Engine** for **Jolt Physics** and the renderer selector for **Compatibility**.

## Run the startup scene

Press **F5** in the editor or run `godot --path .` from the repository root. The window should show the game title and a **Quit** button. Select **Quit** to close it.

After importing, run the headless startup smoke check from the repository root.

```sh
godot --headless --path . --quit-after 10
```

Expect `Startup scene ready.` in the output, no errors, and exit status `0`.

## Repository workflow

- Read the project documents and work on one authorized roadmap task at a time. Branch from the last accepted baseline using `feature/phase-<task-id>-<description>` and stop for owner review. [Repository rules](AGENTS.md)
- Keep scenes and scripts with their feature. Use `snake_case` for files and methods, `PascalCase` for scene nodes, and typed GDScript. The [startup scene](ui/startup/startup.tscn) is the project entry point.
- Place automated checks under `tests/unit/` or `tests/integration/` and manually playable scenes under `tests/sandboxes/` as those files are added. Open a sandbox scene and press **F6**, or pass its actual `res://` path to `godot --path .`. Document its controls, reset steps, and expected result with the task that adds it.

## Local validation and CI

Run the shared validator from the repository root with Python 3.10 or later. Set `GODOT_EXE` to the pinned editor executable, or make it available as `godot` on `PATH`. On Windows, use the console executable. GUT 9.7.1 is included in the checkout.

```sh
python scripts/validate_project.py
python -m unittest discover -s tests/validation -v
```

Use `python3` on systems where that is the Python command. The validator checks the engine and addon pins, imports the project, launches the startup scene headlessly, and checks the GUT exit status and fresh JUnit report. Expect two passing startup tests and exit `0`. The validator prints the path to the run's logs and report under `.godot/validation/`.

The gate tests use disposable projects to verify a clean pass and rejection of an import that logs a script error despite exiting `0`, a failed GUT assertion, and zero tests with a stale passing report present.

GitHub Actions runs both commands on pull requests and pushes to `feature/**` on Ubuntu 24.04. It verifies the official Godot archive's SHA-256 and attaches the project run's logs and JUnit report as `godot-validation`. [Workflow](.github/workflows/godot-validation.yml) · [Task 0C evaluation and version pin](docs/decisions/test_runner_evaluation.md)

Keep source scenes, scripts, Resources, `.import` files and `.uid` sidecars under version control. Godot's editor cache is ignored. Local exports belong in `builds/` or `exports/`. Godot keeps runtime data in `user://`.

## Task 0A preflight record

- Windows x86-64 editor verified as `4.8.stable.official.6b1d9928d` with the Standard edition. Headless import and graphical editor startup both exited successfully. A disposable headless ray cast verified the active Jolt backend against a Godot Physics control and reported the repository root.
- Compatibility is provisional until the Compatibility, Mobile and Forward+ comparison in Task 4G. The engine default of 60 Hz is provisional until the 60 Hz and 120 Hz comparison in Task 1G.
- Installed the official 4.8-stable Standard export templates in Godot's per-user template directory. The archive matched the published SHA-256, its installed manifest reports `4.8.stable`, and the Windows and Linux x86-64 debug and release template binaries matched the archive. [Official release checksums](https://github.com/godotengine/godot-builds/releases/expanded_assets/4.8-stable)
- The pinned editor exported a disposable project in debug and release for Windows and Linux x86-64. Both Windows builds launched headlessly and exited cleanly. Linux binaries were built on Windows, and execution on Linux remains unverified. The repository passed headless import after installation. The automated test runner is scoped to Task 0C.
- Task 0A was accepted by the owner on `feature/phase-0a-workspace-engine-preflight`.

## Task 0B startup record

- Godot `4.8.stable.official.6b1d9928d` passed headless import and the startup smoke check on Windows x86-64. F5 launched the startup scene in the editor, and **Quit** stopped the running project cleanly.
- Task 0B was accepted by the owner on `feature/phase-0b-minimal-startup`. Linux startup remains unverified.
