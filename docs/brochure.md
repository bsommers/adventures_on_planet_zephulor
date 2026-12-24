# Adventures on Planet Zephulor — Brochure

<div align="center">

<img src="img/title.png" width="420" alt="Adventures on Planet Zephulor">

**A classic side-scrolling shooter, alive again.**

![License](https://img.shields.io/badge/license-GPL--2.0--or--later-blue)
![Python](https://img.shields.io/badge/python-3.9%2B-3776ab)
![Platforms](https://img.shields.io/badge/macOS%20%7C%20Linux%20%7C%20Windows-lightgrey)

</div>

---

## 1. The hook

> **"A 20-year-old indie game that refused to stay dead."**

In 2004 one developer built a whole game in Python: 15 levels, parallax skies, a map editor,
an enemy editor, original art, sound and music. Then Python 2 and PyGame 1 vanished, and it
stopped running. This fork brings it back — same levels, same feel — with a single install
command.

## 2. Who it's for

- 🎮 **Players** who want a tight, old-school jump-and-shoot in a few minutes
- 🧰 **Modders** who want to draw their own levels and enemies with the original editors
- 🕹️ **Preservationists** who want a clean, documented port with a record of what changed
- 🐍 **Python developers** who want a small, readable 2D engine to learn from

## 3. Before and after

| | 2004 release | This fork |
|---|---|---|
| Python | 2.3 | 3.9 – 3.13 |
| pygame | 1.x | 2.6 |
| Runs today | ✗ | ✓ |
| Install | manual | `./install.sh` / `install.bat` |
| Old levels and saves | ✓ | ✓ unchanged |
| Safe to open unknown data files | ✗ (pickle) | ✓ restricted loader |

## 4. Highlights

```mermaid
graph TD
    Root[Zephulor]
    Root --> P1[🌍 Two worlds<br/>Paxapart Flats · Mushlump Lowlands]
    Root --> P2[🔫 Run · jump · kneel · shoot<br/>stomp enemies, boss fights]
    Root --> P3[🎁 Power-ups<br/>hearts · fire · invulnerability · jump]
    Root --> P4[🛠️ Built-in editors<br/>map · characters · CLI tools]
    Root --> P5[💾 Quick-save anywhere]
```

<p align="center">
  <img src="img/paxapart_flats-06.png" width="360">
  <img src="img/mushlump_lowlands-04.png" width="360">
</p>

## 5. How it fits together

```mermaid
flowchart LR
    Player([Player]) -->|keys / mouse| Loop[Game loop<br/>20 fps]
    Loop --> World[Map + physics + AI]
    World --> Screen[(pygame display)]
    Data[(Levels · sprites · sound)] --> World
    Editors[Map & character editors] -->|write| Data
```

## 6. Play in a minute

```bash
git clone https://github.com/bsommers/adventures_on_planet_zephulor.git
cd adventures_on_planet_zephulor
./install.sh          # Windows: install.bat
zephulor
```

## 7. More

| Resource | Purpose | Link |
|----------|---------|------|
| 📖 README | Overview, controls | [../README.md](../README.md) |
| 🏗️ Architecture | Modules, file formats | [ARCHITECTURE.md](ARCHITECTURE.md) |
| 🚀 How-To | Install, edit levels, troubleshoot | [HOWTO.md](HOWTO.md) |
| 🔧 Porting notes | What changed from 2004 | [PORTING.md](PORTING.md) |

*Original game © 2003–2004 Aaron Hachez, released under the GPL. Port released under the same license.*
