# Porting notes: Python 2 / PyGame 1.x → Python 3 / pygame 2

Source: `zephulor-source.tar.gz` from the author's site (MD5 `7b58274a5884ce950938bf9fdffe8e42`),
about 8,600 lines. Verified on Python 3.12/3.13 with pygame 2.6.1 on macOS.

## Mechanical changes
- `print` statements, backticks, `has_key`, `file()`, `cPickle`, the `string` module → Python 3 equivalents (`2to3` plus manual review).
- Integer division: every `/` on ints in map/game code became `//`, otherwise scrolling,
  parallax ratios and tile indices would turn into floats. `game_menu.py` keeps true
  division (it computes a percentage).
- `2to3` turns Python 2 `print ("a", b)` into `print(("a", b))`, which prints a tuple. Those
  were cleaned up so messages print as text.
- `colorkey is -1` → `== -1`.

## Data files keep their format
Maps (`.data`), characters, cutscenes (`.scn`), `default.charlist`, the config file and
saved games are all **Python 2 pickles (protocol 0)**, several objects back-to-back per
file. They still load unchanged under Python 3. New saves are written in the same format.

Because unpickling can execute code, all loading goes through `pickleio.py`:
a restricted `Unpickler` that only allows plain data (numbers, strings, lists, tuples,
dicts, sets) and `pygame.Rect`; anything else raises `UnpicklingError`.
Python 2 strings are decoded as latin-1, matching how the original wrote them.

## Bugs found along the way (present in the 2004 code)
- `maptool/interface.py`: `if self.isactive = 0:` — a syntax error.
- `maptool/charmenu.py`: character list is plain text; fixed to read it as text.
- `maploadtool.py` / `scnloadtool.py` usage text printed a tuple.
- The manual says Z fires and X jumps; the code's default map is **Z = jump, X = fire**
  (this repo's docs follow the code).
- `data/firstmap.data` is a truncated early prototype that the loader can't read; the game never uses it.

## Fixed after the port
These date from the original code:
- Closing the window during a wait-for-key cutscene did nothing, and the wait loop used a full CPU core.
- The saved sound-effects volume was not applied until you clicked in the menu.
- Releasing one arrow key stopped the player even while the other was still held.

## Added since the port
- The window can be resized and the picture scales to fit; fullscreen switches without a restart.
- Game controller support (`gamepad.py`).
- The menu works from the keyboard and controller as well as the mouse.
- A readable score, and a confirmation before quitting.
- Automatic mid-level checkpoints (`checkpoints.py`).
- Coyote time: a jump still works for 3 frames after running off a ledge.

## Not changed
Apart from the additions above: game logic, physics, AI, 20 fps tick, data file layout and the
editors' behaviour.
Not verified: real audio output, interactive play feel, the Tk character editor and the
map editor's editing operations (only launch and load were exercised), saves from the
original Python 2 build, and the Windows installer (written but not run on Windows).

## Also
- `eval()` on editor/CLI input in `chared.py` and `maploadtool.py` was replaced with `ast.literal_eval()`.
- This fork's `data/` is the git export's copy of the author's CVS tree. It differs from the 2004 tarball only in
  `paxapart_flats-tileset.bmp` (the newer CVS version is kept) and carries a few extra files
  (icons, WAV versions of the music, `charfileformat`, `lamesettings`).
