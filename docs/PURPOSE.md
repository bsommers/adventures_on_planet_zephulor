# Purpose

## Problem

*Adventures on Planet Zephulor* is a complete, charming, GPL-licensed game from 2004.
Written for Python 2 and PyGame 1.x, it no longer runs on any current Python: it fails at
the first `print` statement, and its Windows build depends on a 20-year-old SDL.
An existing git export of the original CVS history ran `2to3` once but was never made to work.

## Solution

Port the source to Python 3 and pygame 2 with minimal behavioural change, verify every
level actually loads and runs, harden the one dangerous part (unpickling data files), and
add installers and documentation so anyone can play it in a minute.

## Goals
1. **It runs, faithfully.** Same levels, physics, controls, saves.
2. **Old content keeps working.** No data-file conversion; pre-existing level files load as is.
3. **Safe to download and run.** Data and saves can't execute code.
4. **One-command install** on macOS, Linux and Windows.
5. **Preserve attribution and licensing.**

## Non-goals
- **Not** a rewrite or remaster: no new levels, art, or engine redesign.
- **Not** a format migration: pickle stays so the original editors and files keep working.
- **Not** supporting Python 2 any more.
- **Not** packaging as a native app bundle or `.exe` (the installers use a virtualenv).

## Users
| Audience | Need |
|----------|------|
| Players | Install and play without fuss |
| Retro-game preservers | A reference of what changed from the original ([PORTING.md](PORTING.md)) |
| Modders | Working map editor and character editor |
| Python learners | A small, readable 2D game engine |

## Licensing

Verified against the original distribution and the author's download page:

- Every source file carries the header "GNU General Public License, version 2 or (at your option) any later version".
- The author's page states: *"The art and sound work has now been released under the GPL."*
- `manual.txt`: "Released under the GNU General Public License."

GPL redistribution of modified versions is permitted provided the notices, `COPYING.txt` and
source stay with the work, and the modified work is also GPL — all satisfied here. So
a public fork is fine 20 years on. This is not legal advice; one thing worth knowing is that
the page does not itemise third-party contributions to the music, so the claim rests on the
author's blanket statement.

## Trade-offs
- **Pickle retained** (compatibility) over JSON (openness).
- **virtualenv installers** (simple, no admin) over frozen executables (more work, bigger).
- **Minimal edits** to game code (fidelity) over tidying a 2004 codebase.
