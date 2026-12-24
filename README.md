<div align="center">

<img src="docs/img/title.png" alt="Adventures on Planet Zephulor" width="480">

# Adventures on Planet Zephulor

**A 2004 side-scrolling jump-and-shoot, resurrected for Python 3 and pygame 2.**

![Python](https://img.shields.io/badge/python-3.9%E2%80%933.13-3776ab?logo=python&logoColor=white)
![pygame](https://img.shields.io/badge/pygame-2.x-green)
![License](https://img.shields.io/badge/license-GPL--2.0--or--later-blue)
![Platforms](https://img.shields.io/badge/platforms-macOS%20%7C%20Linux%20%7C%20Windows-lightgrey)
![Levels](https://img.shields.io/badge/levels-15-orange)

</div>

You're a lone astronaut on a hostile alien world. Run, jump, kneel, shoot — or stomp
enemies on the head — across fifteen hand-built levels in the Mushlump Lowlands and the
Paxapart Flats. Grab hearts, fire power-ups, invulnerability and super-jumps, hunt for
hidden areas, and find the alternate exits.

Written in 2003–2004 by **Aaron Hachez** for Python 2 and PyGame 1.x. This fork ports it to
modern Python, keeps every level and save file working, and ships one-command installers.

<p align="center">
  <img src="docs/img/paxapart_flats-06.png" width="400" alt="Paxapart Flats">
  <img src="docs/img/mushlump_lowlands-04.png" width="400" alt="Mushlump Lowlands at night">
</p>

---

## Quick start

```bash
git clone https://github.com/bsommers/adventures_on_planet_zephulor.git
cd adventures_on_planet_zephulor
./install.sh            # macOS / Linux
```

On **Windows**, double-click `install.bat` (or run `.\install.ps1` in PowerShell).

Then launch it from the Start Menu / `~/Applications` / your desktop launcher, or:

```bash
~/.local/bin/zephulor            # macOS / Linux
zephulor.cmd                     # Windows
```

Prefer to do it by hand? It's three commands:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt      # Windows: .venv\Scripts\pip
.venv/bin/python zephulor.py                   # Windows: .venv\Scripts\python
```

Requires Python 3.9+. pygame ships its own SDL, so there is nothing else to install.
Details, flags and troubleshooting: [docs/HOWTO.md](docs/HOWTO.md).

## Controls

| Key | Action | | Key | Action |
|-----|--------|-|-----|--------|
| ← / → | Run | | **S** / **L** | Quick-save / quick-load |
| ↓ | Kneel | | **P** | Pause |
| **Z** | Jump | | **Esc** | Menu (setup, controls, save slots, fullscreen) |
| **X** | Fire | | **Q** | Quit (asks first) |

Every key except Esc can be remapped in *Esc → Setup → Controls*.
In the menu, use the arrows, Enter and Backspace, or the mouse.

**Game controller:** d-pad or left stick to move and kneel, A to jump, X or B to fire,
Start for the menu, Back to pause.

You can also kill enemies by landing on them while holding jump.

**Checkpoints** are recorded automatically as you get further into a level; dying returns you
to the latest one. You can still jump for a split second after running off a ledge.

## Command-line options

```
python zephulor.py [--help] [--version] [--no-sound] [--no-parallax]
                   [--speed=TICKS] [--level=FILE.data]
```

`--speed=0` removes the 20 fps cap; `--level=mushlump_lowlands-04.data` starts anywhere.

## What's in the box

```mermaid
flowchart LR
    Z[zephulor.py<br/>main loop] --> M[game_map.py<br/>tiles, scrolling, collisions]
    Z --> H[game_hud.py]
    Z --> U[game_menu.py]
    M --> E[game_entities.py<br/>player + enemies]
    E --> P[game_projectiles.py]
    Z --> S[game_sound.py]
    M & E & S --> D[(data/<br/>maps, sprites, sounds)]
    D -.read by.-> K[pickleio.py<br/>safe loader]
```

```
.
├── zephulor.py          game entry point and main loop
├── game_*.py            map, entities, projectiles, HUD, menu, sound, config
├── pickleio.py          restricted pickle loader for data/save files
├── data/                levels (.data), sprites (.bmp/.png), sounds, music, cutscenes (.scn)
├── maptool/             pygame map editor
├── chared.py            Tk character/enemy editor
├── maploadtool.py       CLI map inspector/editor      scnloadtool.py  CLI cutscene tool
├── tests/smoke.py       headless run of the real game loop with scripted input
├── install.sh / .ps1 / .bat   per-platform installers
└── docs/                architecture, purpose, how-to, brochure
```

## Make your own levels

The original author's editors are included and ported: `maptool/` (map editor),
`chared.py` (enemy/character editor), plus CLI inspectors. See
[docs/HOWTO.md](docs/HOWTO.md#build-or-edit-a-level) and `maptool/manual.txt`.

## Documentation

| Document | What's in it |
|----------|--------------|
| [docs/HOWTO.md](docs/HOWTO.md) | Install, run, remap, edit levels, test, troubleshoot |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | Modules, game loop, file formats, design decisions |
| [docs/PURPOSE.md](docs/PURPOSE.md) | Why this port exists, goals and non-goals |
| [docs/PORTING.md](docs/PORTING.md) | Exactly what changed from the 2004 Python 2 release |
| [docs/brochure.md](docs/brochure.md) | One-page showcase |

## Tests

```bash
.venv/bin/python tests/smoke.py 400                          # move, jump, fire, save, load
.venv/bin/python tests/smoke.py 150 paxapart_flats-05.data   # any level
.venv/bin/python tests/gameplay.py                           # checkpoints and coyote time
```

Runs headless (SDL dummy video/audio) and writes screenshots to a temp directory.

## Credits & license

*Adventures on Planet Zephulor* — all code, artwork and sound © 2003–2004
[Aaron Hachez](https://www.hollowworks.com/downloads/adventuresonplanetzephulor/), with
contributions by Andrew A. Meier. The author released the code, art and sound under the
**GNU General Public License, version 2 or (at your option) any later version** — see
[COPYING.txt](COPYING.txt). `LGPL.txt` covers the pygame/SDL libraries the original
distribution bundled. The Python 3 port is released under the same terms.

Forked from [JohnTimothyDaly/adventures_on_planet_zephulor](https://github.com/JohnTimothyDaly/adventures_on_planet_zephulor),
which migrated the author's CVS history to git.
