"""gamepad.py

   Turns game controller input into the key presses the game already understands.

   This file is part of "Adventures on Planet Zephulor" and is distributed under
   the GNU General Public License, version 2 or later. See COPYING.txt.
"""

import pygame
from pygame.locals import *
from pygame._sdl2 import controller

from game_config import config

# How far a stick must be pushed to count (the range is -32768..32767)
DEADZONE = 16000

# Connected controllers, by instance id
_pads = {}

# Inputs currently held down (button or stick direction) -> the key each one sent
_active = {}

def _key_for(button, mode):
    """The key a button stands for. mode is 'game', 'menu' or 'scene'"""

    if mode == 'scene':
        # Any button moves on; B and Start skip the whole scene
        if button in (CONTROLLER_BUTTON_B, CONTROLLER_BUTTON_START):
            return K_ESCAPE
        return K_SPACE

    if button == CONTROLLER_BUTTON_START:
        return K_ESCAPE

    if mode == 'menu':
        return {CONTROLLER_BUTTON_DPAD_UP: K_UP,
                CONTROLLER_BUTTON_DPAD_DOWN: K_DOWN,
                CONTROLLER_BUTTON_DPAD_LEFT: K_LEFT,
                CONTROLLER_BUTTON_DPAD_RIGHT: K_RIGHT,
                CONTROLLER_BUTTON_A: K_RETURN,
                CONTROLLER_BUTTON_B: K_BACKSPACE}.get(button)

    action = {CONTROLLER_BUTTON_DPAD_DOWN: 'Kneel',
              CONTROLLER_BUTTON_DPAD_LEFT: 'Left',
              CONTROLLER_BUTTON_DPAD_RIGHT: 'Right',
              CONTROLLER_BUTTON_A: 'Jump',
              CONTROLLER_BUTTON_B: 'Fire',
              CONTROLLER_BUTTON_X: 'Fire',
              CONTROLLER_BUTTON_BACK: 'Pause'}.get(button)

    if action:
        return config.key(action)

def _press(source, button, mode, out):
    key = _key_for(button, mode)
    if key is None or source in _active:
        return

    already = key in _active.values()
    _active[source] = key

    if not already:
        out.append(pygame.event.Event(KEYDOWN, key=key, pad=True))

def _release(source, out):
    key = _active.pop(source, None)

    # Keep the key down if the stick or another button still holds it
    if key is not None and key not in _active.values():
        out.append(pygame.event.Event(KEYUP, key=key, pad=True))

def translate(events, mode):
    """Return events with controller input replaced by key events"""

    out = []

    for event in events:
        if event.type == CONTROLLERDEVICEADDED:
            pad = controller.Controller(event.device_index)
            _pads[pad.as_joystick().get_instance_id()] = pad
        elif event.type == CONTROLLERDEVICEREMOVED:
            _pads.pop(event.instance_id, None)
            for source in [s for s in _active if s[0] == event.instance_id]:
                _release(source, out)
        elif event.type == CONTROLLERBUTTONDOWN:
            _press((event.instance_id, 'button', event.button), event.button, mode, out)
        elif event.type == CONTROLLERBUTTONUP:
            _release((event.instance_id, 'button', event.button), out)
        elif event.type == CONTROLLERAXISMOTION:
            # The left stick behaves like the d-pad
            if event.axis == CONTROLLER_AXIS_LEFTX:
                sides = ((-1, CONTROLLER_BUTTON_DPAD_LEFT), (1, CONTROLLER_BUTTON_DPAD_RIGHT))
            elif event.axis == CONTROLLER_AXIS_LEFTY:
                sides = ((-1, CONTROLLER_BUTTON_DPAD_UP), (1, CONTROLLER_BUTTON_DPAD_DOWN))
            else:
                continue

            for sign, button in sides:
                source = (event.instance_id, event.axis, sign)
                if event.value * sign > DEADZONE:
                    _press(source, button, mode, out)
                else:
                    _release(source, out)
        else:
            out.append(event)

    return out

def held(key):
    """Is this key held down, on the keyboard or a controller?"""

    return key in _active.values() or bool(pygame.key.get_pressed()[key])

def init():
    controller.init()
