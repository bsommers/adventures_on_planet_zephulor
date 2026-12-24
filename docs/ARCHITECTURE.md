# Architecture

## System overview

A single-process pygame game. `zephulor.py` owns the window and the main loop; everything
else is a module it calls once per frame. All content — levels, enemies, sounds, cutscenes —
is data in `data/`, so adding a level or enemy needs no code change.

```
 keyboard / mouse ──► zephulor.py ──► map_base.sync()      physics, AI, collisions
                      main loop       map_base.makelist()  visible tiles
   20 ticks/s ───────►               map_base.draw()      parallax + tiles + sprites
                                      hud.draw() / menu.draw()
                                      pygame.display.flip()
```

```mermaid
flowchart TD
    Z[zephulor.py<br/>main loop, input, saves, cutscenes] --> CFG[game_config.py<br/>config_base]
    Z --> MAP[game_map.py<br/>map_base]
    Z --> HUD[game_hud.py<br/>hud]
    Z --> MENU[game_menu.py<br/>menu_base]
    Z --> SND[game_sound.py<br/>music_base, sfxlist]
    MAP --> ENT[game_entities.py<br/>player, char]
    ENT --> PRJ[game_projectiles.py<br/>bullet_group]
    MAP --> IMG[myimg.py<br/>loadimage, loadtiles]
    ENT --> IMG
    MAP --> PIO[pickleio.py]
    ENT --> PIO
    SND --> PIO
    CFG --> PIO
    PIO --> DATA[(data/)]
```

## Components

| Module | Key types | Responsibility |
|--------|-----------|----------------|
| `zephulor.py` | `main()`, `cutscene()`, `savegame()`, `loadgame()`, `prefetchload()` | Window, event loop, level transitions, save/load, cutscene player, CLI flags |
| `game_config.py` | `config_base` | Screen size, volumes, fullscreen, key bindings; persisted to `~/.zephulor/main.cfg` |
| `game_map.py` | `map_base` | Loads a level; tile grid, 3-layer parallax backgrounds, scrolling (`hardcenter`/`softcenter`), tile collisions (`coldetmap`), entity collisions (`charcol`, `playercharcol`), level-exit state |
| `game_entities.py` | `base_entity`, `char`, `player` | Sprites, animation, physics, AI flags, damage, power-ups. `char` = enemies and pickups; `player` = the astronaut |
| `game_projectiles.py` | `base_bullet`, `bullet_group` | Bullets and their collisions |
| `game_hud.py` | `hud` | Hearts, power-up icons, score |
| `game_menu.py` | `menu_base`, `menu_item*` | Esc menu: setup, key remap (`menu_item_keyvar`), volume sliders (`menu_item_slider`) |
| `game_sound.py` | `sfx`, `sfxlist`, `music_base` | Per-entity sound effects (`entsndlist.data`) and streamed music |
| `myimg.py` | `loadimage`, `loadtiles` | Image and tileset loading with colour keys |
| `pickleio.py` | `load`, `dump` | Restricted pickle reader/writer (see [PORTING.md](PORTING.md)) |
| `maptool/` | own copies of `game_map`/`game_entities` | Map editor (pygame) |
| `chared.py` | Tk app | Enemy/character file editor |
| `maploadtool.py`, `scnloadtool.py` | CLI | Inspect/edit map and cutscene files |

## Frame lifecycle

```
 main loop                 map_base                 entities
     │                        │                        │
     │── KEYDOWN: left_on()/jump_on()/addbullet() ────►│ player
     │── sync() ─────────────►│── update + AI ────────►│ every char
     │                        │◄── collisions ─────────│
     │◄── state == 3 ? ───────│  (end-of-level tile)
     │── makelist() ─────────►│
     │── draw(screen) ───────►│
     │── hud.draw(); display.flip(); clock.tick(20)
```

1. Poll events. Key bindings come from `config.key(name)`.
2. If not paused or in the menu: `map1.sync()` advances physics/AI, `makelist()` selects
   on-screen tiles, `draw()` paints parallax layers, tiles and sprites, then the HUD.
3. When the player reaches an end-of-level tile the map's state becomes 3; the loop plays
   `load.scn`, looks up the next map, loads it, and carries over hit points and damage values.

## Data formats

Everything under `data/` except media is a sequence of pickled objects read back-to-back
from one file (protocol 0).

| File | Objects, in order |
|------|------------------|
| Map `*-NN.data` | width, height, tilewidth, tileheight, tilefile, maplist (tile ids), mapdata (per-tile flags), chardata (`(charfile, x, y)` list), nextmaplist (`{tile index: next map}`), bgtag (prefix for `*-bkg0/1/2.bmp`), musicfile |
| Character `*.data` | imageattrib, image, name, boundoffset, cel_list, animation index list, aiflags, bulletxyoff, bulletkneelxyoff, dataflags (e.g. `boss`) |
| Cutscene `*.scn` | entry count, next map (or None), wait flag, then one image name per frame |
| `entsndlist.data` | count, then sound file names |
| `default.charlist` | plain text: one character file per line (editor only) |
| `~/.zephulor/main.cfg` | screenwidth, screenheight, musicvol, soundvol, fullscreen, keymap |
| `~/.zephulor/NNN.sav` | map file, viewport, player state (rects, hit points, velocities, animation, score, …), then state for each enemy in map order |

Level progression is data: `nextmaplist` maps a tile index to the next map, which is how
levels have multiple exits. Names ending in `scn` are played as cutscenes.

```mermaid
flowchart LR
    P1[flats-01] --> P2[flats-02] --> P3[flats-03] --> P4[flats-04]
    P4 --> P5[flats-05]
    P4 --> P6[flats-06]
    P5 --> P7[flats-07]
    P5 --> P8[flats-08]
    P6 --> P7
    P6 --> P8
    P7 --> P8
    P8 --> M1[lowlands-01] --> M2[lowlands-02] --> M3[lowlands-03] --> M4[lowlands-04]
    M4 --> M5[lowlands-05]
    M4 --> M6[lowlands-06]
    M5 --> M7[lowlands-07]
    M6 --> M7
    M7 --> E[end.scn]
```

*(Read from each map's `nextmaplist`; "flats" = Paxapart Flats, "lowlands" = Mushlump Lowlands.)*

## Key design decisions

**Content as data, not code.** Levels, enemies and cutscenes are pickled files with
dedicated editors. *Consequence:* modders never touch Python, but the format is a
Python-specific serialisation, which is why the port keeps pickle and hardens the loader
rather than converting formats.

**Keep the pickle format, restrict the reader.** Alternatives were converting 100+ data
files to JSON or using plain `pickle.load`. A restricted `Unpickler` preserves all original
content and old saves while closing the arbitrary-code-execution hole. *Cost:* the format
stays opaque and Python-only.

**Fixed 20 fps tick.** Physics is per-frame, not per-second, so game speed equals frame
rate. `--speed=N` changes the tick rate and therefore the game speed.

**Editors carry their own copies** of `game_map.py`/`game_entities.py`, edited for
tile/char placement. *Consequence:* engine fixes must be mirrored by hand.

## Security boundaries

Data and save files are untrusted input: parsed only by `pickleio`. Config and saves are
written to `~/.zephulor` (mode 0700, created on first run); on systems without `HOME` a
`conf/` directory next to the game is used. The game makes no network connections.

## Known limitations

- Resolution is fixed by the config (default 640×480); there is no scaling.
- Game speed is tied to frame rate (see above).
- Several modules use bare `except:`, so some load failures print a message and carry on.
- Audio and real-time input were not exercised in headless testing.
