"""Automatic mid-level checkpoints.

A checkpoint is recorded once the player has stood safely on solid ground for a
moment, somewhere at least SPACING pixels from the level start and from every
earlier checkpoint.  Dying returns the player to the latest one instead of the
start of the level.  No level data is needed.

Checkpoints last until the level is left; they are not written to save files.

GPL-2.0-or-later, like the rest of the game.
"""

import game_hud

# Minimum distance between checkpoints: one screen width
SPACING = 640
# Frames the player must stand safely before a spot counts
SETTLE = 5
# Frames of damage protection after returning, in case an enemy is waiting
SAFE_FRAMES = 30


class checkpoints:

    def __init__(self, level):
        self.level = level
        self.reset()

    def reset(self):
        """Forget all checkpoints, so death returns to the start of the level"""
        self.saved = None
        self.visited = [tuple(self.level.playerchar.begmaprect[:2])]
        self.settled = 0
        self.last = None

    def update(self):
        """Call once per frame, after collisions have been resolved"""
        player = self.level.playerchar

        safe = not (player.falling or player.jumping or player.dying
                    or player.dead or player.offscreen or player.slowrate or player.damagesafe > 0
                    or player.state['kneeling'])

        # Also require level footing and no more than a walking step since the
        # last frame, so a spot where the map is still pushing us is not used
        x, y = player.maprect[0], player.maprect[1]
        if self.last is None:
            safe = False
        else:
            safe = safe and y == self.last[1] and abs(x - self.last[0]) <= player.rightspeed
        self.last = (x, y)

        self.settled = self.settled + 1 if safe else 0

        if self.settled < SETTLE:
            return

        for (cx, cy) in self.visited:
            if (x - cx) ** 2 + (y - cy) ** 2 < SPACING ** 2:
                return

        self.visited.append((x, y))
        self.saved = (self.level.viewport[:], player.screenrect[:],
                      player.maprect[:], player.boundrect[:])
        game_hud.mainhud.notify("Checkpoint")

    def restore(self):
        """Move a freshly reset level to the latest checkpoint, if there is one"""
        self.settled = 0
        self.last = None
        level = self.level
        level.playerprojectiles.bulletlist = []
        level.npcprojectiles.bulletlist = []

        if self.saved is None:
            return

        viewport, screenrect, maprect, boundrect = self.saved
        level.viewport = viewport[:]
        level.playerchar.screenrect = screenrect[:]
        level.playerchar.maprect = maprect[:]
        level.playerchar.boundrect = boundrect[:]
        level.playerchar.damagesafe = SAFE_FRAMES

        # Enemies were reset relative to a viewport at the top left of the map
        for char in level.charlist:
            char.adjposscr(x=-viewport[0], y=-viewport[1])
