"""Headless smoke test: runs the real game loop with scripted input.

Usage:  python tests/smoke.py [frames] [level.data]
Uses SDL dummy drivers and a throwaway HOME so it never touches real config.
Writes screenshots to a temp dir and prints their paths.
"""
import os, sys, tempfile, runpy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
home = tempfile.mkdtemp(prefix="zeph-home-")
os.environ.update(HOME=home, SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")
frames = int(sys.argv[1]) if len(sys.argv) > 1 else 400
level = sys.argv[2] if len(sys.argv) > 2 else None

import pygame
from pygame.locals import *

shots = os.environ.get("ZEPH_SHOTS") or tempfile.mkdtemp(prefix="zeph-shots-")
os.makedirs(shots, exist_ok=True)
state = {"n": 0}
real_flip = pygame.display.flip
real_get = pygame.event.get


def ev(t, **kw):
    return pygame.event.Event(t, **kw)

# frame -> list of events (default key map: arrows, space/ctrl etc. looked up from config)
script = {}

def flip():
    if sys._getframe(1).f_code.co_name == "cutscene":
        return real_flip()
    state["n"] += 1
    n = state["n"]
    if n in (5, 100, 250, frames - 1):
        p = os.path.join(shots, "frame%04d.png" % n)
        pygame.image.save(pygame.display.get_surface(), p)
        print("screenshot", p)
    if n >= frames:
        print("OK: ran %d frames" % n)
        raise SystemExit(0)
    real_flip()


def get(*a, **k):
    real_get(*a, **k)
    if sys._getframe(1).f_code.co_name == "cutscene":
        return [ev(KEYDOWN, key=K_SPACE)]  # dismiss any wait-for-key scene
    n = state["n"]
    import game_config
    c = game_config.config
    out = []
    if n == 20: out.append(ev(KEYDOWN, key=c.key('Right')))
    if n == 60: out.append(ev(KEYDOWN, key=c.key('Jump')))
    if n == 62: out.append(ev(KEYUP, key=c.key('Jump')))
    if n == 70: out.append(ev(KEYDOWN, key=c.key('Fire')))
    if n == 120: out.append(ev(KEYDOWN, key=c.key('QuickSave')))
    if n == 200: out.append(ev(KEYUP, key=c.key('Right')))
    if n == 210: out.append(ev(KEYDOWN, key=c.key('Left')))
    if n == 300: out.append(ev(KEYDOWN, key=c.key('QuickLoad')))
    return out

pygame.display.flip = flip
pygame.event.get = get
# neutralise waits so cutscenes don't stall the test
pygame.time.wait = lambda ms: 0
pygame.time.delay = lambda ms: 0

sys.path.insert(0, ROOT)
os.chdir(ROOT)
sys.argv = [os.path.join(ROOT, "zephulor.py"), "--speed=0"] + (["--level=" + level] if level else [])
runpy.run_path(os.path.join(ROOT, "zephulor.py"), run_name="__main__")
