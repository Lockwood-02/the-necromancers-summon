# The Necromancer's Summon

An offline first-person 3D action roguelite for Windows and Linux.

## Development prerequisites

- Git and the **Godot 4.8-stable Standard** editor. Use the matching **4.8-stable Standard** export templates. Both are available from the [official Godot release archive](https://godotengine.org/download/archive/4.8-stable/).
- Install the templates through **Editor → Manage Export Templates** and confirm `4.8.stable` is installed. The templates are needed for exports. The editor and headless import can run before they are installed.
- The [game design](GAME_DESIGN.md), [technical architecture](TECHNICAL_ARCHITECTURE.md), and [development roadmap](DEVELOPMENT_ROADMAP.md) are in the repository root.

## Preflight

Run these commands from the Git root, which contains `project.godot`. Use the pinned editor executable for `godot`. On Windows, use the accompanying `*_console.exe` for terminal output. If its path is configured in `GODOT_EXE`, replace `godot` with `& $env:GODOT_EXE` in PowerShell.

```sh
git rev-parse --show-toplevel
godot --version
godot --headless --path . --import
godot --editor --path .
```

The editor should open **The Necromancer's Summon** with an empty workspace. Check **Project Settings → Physics → 3D → Physics Engine** for **Jolt Physics** and the renderer selector for **Compatibility**. The main scene is scheduled for Task 0B.

Keep source scenes, scripts, Resources, `.import` files and `.uid` sidecars under version control. Godot's editor cache is ignored. Local exports belong in `builds/` or `exports/`. Godot keeps runtime data in `user://`.

## Task 0A preflight record

- Windows x86-64 editor verified as `4.8.stable.official.6b1d9928d` with the Standard edition. Headless import and graphical editor startup both exited successfully. A disposable headless ray cast verified the active Jolt backend against a Godot Physics control and reported the repository root.
- Compatibility is provisional until the Compatibility, Mobile and Forward+ comparison in Task 4G. The engine default of 60 Hz is provisional until the 60 Hz and 120 Hz comparison in Task 1G.
- Installed the official 4.8-stable Standard export templates in Godot's per-user template directory. The archive matched the published SHA-256, its installed manifest reports `4.8.stable`, and the Windows and Linux x86-64 debug and release template binaries matched the archive. [Official release checksums](https://github.com/godotengine/godot-builds/releases/expanded_assets/4.8-stable)
- The pinned editor exported a disposable project in debug and release for Windows and Linux x86-64. Both Windows builds launched headlessly and exited cleanly. Linux binaries were built on Windows, and execution on Linux remains unverified. The repository passed headless import after installation. The automated test runner is scoped to Task 0C.
- Task 0A was accepted by the owner on `feature/phase-0a-workspace-engine-preflight`.
