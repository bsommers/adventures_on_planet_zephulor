# How-To Guide

- [Install](#install) · [Run](#run) · [Remap keys](#remap-keys-and-change-settings) · [Save and load](#save-and-load)
- [Build or edit a level](#build-or-edit-a-level) · [Edit enemies](#edit-enemies) · [Run the tests](#run-the-tests)
- [Troubleshoot](#troubleshoot) · [Uninstall](#uninstall)

## Install

**Prerequisite:** Python 3.9 or newer. (pygame provides its own SDL.)

| Platform | Command | What it does |
|----------|---------|--------------|
| macOS / Linux | `./install.sh` | Creates `.venv`, installs pygame, writes the `zephulor` launcher to `~/.local/bin`, plus `~/Applications/Adventures on Planet Zephulor.command` (macOS) or a menu entry (Linux) |
| Windows | double-click `install.bat`, or `.\install.ps1` (add `-Desktop` for a desktop icon) | Creates `.venv`, installs pygame, adds a Start Menu shortcut and `zephulor.cmd` |

`./install.sh --help` lists options (`--bin-dir`, `--python`, `--no-launcher`).
Nothing needs admin rights; nothing is installed outside the repo except the launcher/shortcut.

**Installing Python:** macOS `brew install python`; Debian/Ubuntu `sudo apt install python3 python3-venv`;
Windows `winget install Python.Python.3.12`.

**Manual install** (any platform):

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt     # Windows: .venv\Scripts\pip ...
```

## Run

```bash
zephulor                                   # via the launcher
.venv/bin/python zephulor.py [options]     # directly
```

| Option | Meaning |
|--------|---------|
| `--level=mushlump_lowlands-04.data` | Start at a specific level (files in `data/`) |
| `--speed=N` | Frame delay ticks (default 20; `0` = uncapped, much faster game) |
| `--no-sound` | Disable music and effects |
| `--no-parallax` | Disable parallax backgrounds (faster on slow machines) |
| `--help`, `--version` | |

The first run shows the intro scene (press a key to advance each screen).

## Remap keys and change settings

Press **Esc** → *Setup* → *Controls*, click an action, press the new key (Esc itself is reserved).
*Sound* has volume sliders (left/right arrows); *Fullscreen* toggles fullscreen.
The window can be resized and the picture scales to fit. Controllers work without setup; binding
a new key needs the keyboard. Settings persist in
`~/.zephulor/main.cfg`; delete that file to reset.

## Checkpoints

A **Checkpoint** message appears when one is recorded: stand or walk safely on solid ground
at least a screen's width from the level start and from earlier checkpoints. Dying returns
you there, with enemies reset as before. Checkpoints are not written to save files, and
loading a save or leaving the level clears them.

## Save and load

- **S** saves to the quick slot, **L** loads it.
- *Esc → Save / Load* use a separate slot (the two don't share).
- Files are in `~/.zephulor/` (`000.sav` quick, `001.sav` menu). On Windows without a `HOME`
  variable they are in `conf\` next to the game.

## Build or edit a level

You need Tk for the character editor and pygame for the map editor. The editors run from
their own directories because they look for `../data`.

```bash
cd maptool
../.venv/bin/python main.py paxapart_flats-01.data                   # edit existing (name inside data/)
../.venv/bin/python main.py create mymap-01.data \
    paxapart_flats-tileset.bmp 100 50 paxapart_flats-bkg paxapart_flats.mp3   # new: width/height in tiles
```

Keys: **F1** save, **F5** load, **1–4** erase/invisible/end-of-level/NPC-block tile types,
**Space** paints the selected tiles, **P/L/T/R/B/D/S** set tile flags. Full list in
`maptool/manual.txt`.

Link levels together with the CLI tool:

```bash
.venv/bin/python maploadtool.py --show --map=data/paxapart_flats-01.data
.venv/bin/python maploadtool.py --map=data/mymap-01.data --nextmaplist="{3497: 'mymap-02.data'}" --save
```

Run it with no arguments for the full usage text. Test with `zephulor --level=mymap-01.data`.

## Edit enemies

```bash
.venv/bin/python chared.py data/angry_eye.data      # needs tkinter
```

Fill in the fields; place the cursor in the last field and press Return to save.
Flags are documented only in `game_entities.py` (the `char.load` method). Add the new
file name to `data/default.charlist` so the map editor offers it.

## Run the tests

```bash
.venv/bin/python tests/smoke.py 400                         # scripted play through level 1
.venv/bin/python tests/smoke.py 150 mushlump_lowlands-03.data
.venv/bin/python tests/gameplay.py                          # checkpoints and coyote time
```

The smoke test uses SDL dummy drivers and a temporary `HOME`, so it never touches your real
settings. It exits 0 and prints `OK: ran N frames`; screenshots land in a temp folder
(or `ZEPH_SHOTS=/some/dir`). It exercises move, jump, fire, quick-save and quick-load.

## Troubleshoot

**`Python 3.9 or newer is required`** — install Python (see above) and re-run, or pass `--python /path/to/python3`.

**Linux: `Could not create a virtual environment`** — install the venv module: `sudo apt install python3-venv`.

**Windows: script blocked** — use `install.bat`, which runs the script with a one-off execution-policy bypass.

**`pip install` can't find pygame** — your Python may be newer than pygame's wheels. Install Python 3.12 or 3.13.

**No sound / "Error initializing sound system"** — the game continues silently. Check your audio device, or use `--no-sound`.

**`forbidden global in data file`** — the data or save file contains something other than plain data; it was refused on purpose. Re-download the original, or delete the save.

**Game too fast/slow** — speed is tied to frame rate; use `--speed=` (higher number = longer delay between frames).

**Start over** — delete `~/.zephulor`.

## Uninstall

```bash
./install.sh --uninstall          # Windows: .\install.ps1 -Uninstall
```

Removes the launcher, menu entries and `.venv`. Saves in `~/.zephulor` are kept.
