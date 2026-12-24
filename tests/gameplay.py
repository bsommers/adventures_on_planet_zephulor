"""Headless tests for coyote time and checkpoints, on the real levels.

Usage:  python tests/gameplay.py
"""
import glob, os, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ.update(SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")
sys.path.insert(0, ROOT)

import pygame
pygame.init()
screen = pygame.display.set_mode((640, 480))

from game_config import config
config.datadir = os.path.join(ROOT, "data")
config.confdir = tempfile.mkdtemp(prefix="zeph-home-")

import game_entities, game_map, game_sound, game_hud

game_hud.mainhud.load('heart.bmp', (10, 4), 'bullet1.bmp', (10, 20), 'eheart.bmp', (10, 460), (550, 455))
LEVELS = sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "data", "*_*-??.data")))


def step(level, frames=1):
    for _ in range(frames):
        level.sync()
        level.makelist()
        level.draw(screen)
        game_hud.mainhud.draw(screen)


def load(name):
    level = game_map.map_base()
    level.load(name, viewrect=[0, 0, 640, 480])
    level.charlist = []  # no enemies unless a test wants them
    step(level, 40)
    return level


def shift(level, dx, dy):
    p = level.playerchar
    p.adjposscr(x=dx, y=dy)
    p.adjposmap(x=dx, y=dy)


def place(level, x, y):
    """Put the player at a map position with the camera on them"""
    p = level.playerchar
    shift(level, x - p.maprect[0], y - p.maprect[1])
    vx = max(0, min(x + p.width // 2 - 320, level.width - 640))
    vy = max(0, min(y + p.height // 2 - 240, level.height - 480))
    level.viewport = [vx, vy, vx + 640, vy + 480]
    p.screenrect = [x - vx, y - vy, x - vx + p.width, y - vy + p.height]


def on_ground(level):
    """True if a solid tile (or the bottom of the map) is right under the player"""
    left, _, right, bottom = level.playerchar.boundrect
    if bottom >= level.height - 1:
        return True
    row = bottom // level.tileheight
    for col in range(left // level.tilewidth, right // level.tilewidth + 1):
        n = row * level.tileswide + col
        if level.maplist[n] != -1 and level.mapdata[n] and not level.mapdata[n][2]:
            return True
    return False


def jump_after(frames_airborne):
    """Leave the ground without jumping, press jump later, report whether it rose"""
    level = load("paxapart_flats-01.data")
    p = level.playerchar
    assert not p.falling and p.airtime == 0, "player did not settle"
    shift(level, 0, -200)
    step(level, frames_airborne)
    assert p.falling
    before = p.maprect[1]
    p.jump_on()
    step(level)
    return p.maprect[1] < before


def test_coyote():
    for n in (1, 2, 3):
        assert jump_after(n), "jump refused %d frames after the ledge" % n
    for n in (4, 6):
        assert not jump_after(n), "jump allowed %d frames after the ledge" % n


def test_no_double_jump():
    level = load("paxapart_flats-01.data")
    p = level.playerchar
    p.jump_on()
    step(level, 2)
    p.jump_off()
    step(level)
    before = p.maprect[1]
    assert p.falling and p.airtime is None
    p.jump_on()
    step(level)
    assert p.maprect[1] > before


def find_spot(level):
    """Drop the player around the level until a checkpoint is recorded"""
    p = level.playerchar
    start = p.maprect[:]
    for x in range(700, level.width - 100, 64):
        for y in range(0, level.height - 100, 160):
            p.hitpoints, p.damagesafe, p.dying, p.dead = 99, 0, 0, 0
            place(level, x, y)
            step(level, 30)
            if level.checkpoints.saved and p.hitpoints == 99:
                return start
            level.checkpoints.reset()
    raise AssertionError("no checkpoint spot found in " + level.mapfile)


def test_checkpoints_on_every_level():
    for name in LEVELS:
        level = load(name)
        assert level.checkpoints.saved is None, name + ": checkpoint at the start"
        start = find_spot(level)
        p = level.playerchar
        spot = level.checkpoints.saved[2]
        assert abs(spot[0] - start[0]) + abs(spot[1] - start[1]) >= 640, name

        assert on_ground(level), name + ": checkpoint in mid-air"

        p.dead = p.dying = 1
        step(level)
        assert p.maprect == spot, "%s: respawned at %s, not %s" % (name, p.maprect, spot)
        assert p.screenrect[0] == p.maprect[0] - level.viewport[0], name
        assert p.screenrect[1] == p.maprect[1] - level.viewport[1], name
        step(level, 20)
        assert p.maprect[1] == spot[1] and p.hitpoints == p.basehitpoints, name + ": unsafe spot"
        assert not p.offscreen and on_ground(level), name + ": not standing after respawn"

        level.checkpoints.reset()
        p.dead = p.dying = 1
        step(level)
        assert p.maprect == p.begmaprect, name + ": reset did not return to the start"


def test_enemies_line_up_after_respawn():
    level = game_map.map_base()
    level.load("paxapart_flats-01.data", viewrect=[0, 0, 640, 480])
    enemies, level.charlist = level.charlist, []
    step(level, 40)
    find_spot(level)
    level.charlist = enemies
    level.playerchar.dead = 1
    step(level)
    for char in level.charlist:
        assert char.screenrect[0] == char.maprect[0] - level.viewport[0]
        assert char.screenrect[1] == char.maprect[1] - level.viewport[1]


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            test()
            print("ok", name)
