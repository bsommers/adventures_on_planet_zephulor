#!/usr/bin/env python
"""zephulor.py

   Adventures on Planet Zephulor by Aaron Hachez. 

   All code, artwork, and sound copyright (C) 2003, Aaron Hachez.

   ----------------------------------------------------------------------------------------

   This file is part of "Adventures on Planet Zephulor".

   A copy of the GNU General Public License should be included with any
   redistribution of this program in a file named "COPYING.txt".

   "Adventures on Planet Zephulor" is free software; you can redistribute it and/or modify
   it under the terms of the GNU General Public License as published by
   the Free Software Foundation; either version 2 of the License, or
   (at your option) any later version.

   "Adventures on Planet Zephulor" is distributed in the hope that it will be useful,
   but WITHOUT ANY WARRANTY; without even the implied warranty of
   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
   GNU General Public License for more details.

   You should have received a copy of the GNU General Public License
   along with "Adventures on Planet Zephulor"; if not, write to the Free Software
   Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA  02111-1307  USA

   ----------------------------------------------------------------------------------------

   "Adventures on Planet Zephulor" uses the following libraries:

   PyGame
   SDL

   Both are at the time of this writing, licensed under the GNU LGPL. Please see
   the included file LGPL for details 
"""

# init the SDL window
import pygame, os, sys, pickleio, gamepad
from pygame.locals import *

# We load the config first
from game_config import *

# The level to load at start
startlevel = 'paxapart_flats-01.data'

# Get the path to this script to find path to data files
config.datadir = os.path.dirname(sys.argv[0])
config.datadir = os.path.abspath(config.datadir)
config.datadir = os.path.join(config.datadir, 'data')

# First we need to look and see if there is a dir for config and save files
# if not, we need to create it. By default we will create it in the user's home dir
# under any OS that has an "os.environ['HOME']" var. Otherwise, create it in the
# directory where the game resides.
try:
    config.confdir = os.path.join(os.environ['HOME'], ".zephulor")
except:
    config.confdir = os.path.dirname(sys.argv[0])
    config.confdir = os.path.abspath(config.confdir)
    config.confdir = os.path.join(config.confdir, 'conf')

if not os.access(config.confdir, os.F_OK):
    os.mkdir(config.confdir)
    os.chmod(config.confdir, 0o700)

if not os.access(config.confdir, os.W_OK) or not os.access(config.confdir, os.X_OK) or not os.access(config.confdir, os.R_OK):
    print("The configuration directory:\n")
    print(config.confdir)
    print("\ndoes not appear to have the correct permissions,")
    print("please verify that you have read, write and execute permissions for that directory.")

# Load the configuration data -- This is the only location where we specified the config filename
config.load('main.cfg')

pygame.init()
gamepad.init()

# Check to see whether some modules that could cause problems initialized properly
if not pygame.font.get_init(): 
    print("Error, font init failed, game may not run properly")
if not pygame.mixer.get_init(): 
    print("Error initializing sound system. Sound disabled.")
    print("If your sound card is properly configured and works in other applications,")
    print("please report it at https://github.com/bsommers/adventures_on_planet_zephulor")
    print("with the details of this error message,")
    print("and your system specifications (Operating system, sound card, drivers, etc...)")
    config.nomusic = 1
    config.nosfx = 1

# This checks for command line arguments
for item in sys.argv:
    # Code for the following two items contributed by Andy Meier -- Added 2004.10.07
    if item in ("--help", "-h"):
        print("Usage: zephulor.py [OPTIONS]")
        print("Adventures on Planet Zephulor -- a side scrolling jump and shoot game.")
        print()
        print("Options:")
        print("  -h, --help             output this help page and exit")
        print("  -v, --version          output version information and exit")
        print("      --no-sound         disable audio")
        print("      --no-parallax      disable parallax scrolling")
        print("      --speed=X          adjust frame delay (Game speed)")
        print("                         default speed is 20 ticks")
        print("                         speed 0 runs the game at the maximum rate")
        print("      --level=FILENAME   start game at the specified level")
        print()
        print("Report bugs at https://github.com/bsommers/adventures_on_planet_zephulor")
        sys.exit()
    elif item in ("--version", "-v"):
        print("Adventures on Planet Zephulor 2004.10.23")
        print("Written by Aaron Hachez.")
        print("With contributions by Andy Meier")
        print()
        print("Copyright 2004 (C) Aaron Hachez.")
        print("This is free software; see the source for copying conditions.  There is NO")
        print("warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.")
        sys.exit()
    elif item == "--no-sound":
        config.nomusic = 1
        config.nosfx = 1
    elif item == "--no-parallax":
        config.noparallax = 1
    elif item.find("--speed=") > -1:
        array = item.split("=")
        config.gamespeed = int(array[1])
    elif item.find("--level=") > -1:
        # If specified, change starting level to user specified
        array = item.split("=")
        startlevel = array[1]

# These must follow the init
from game_entities import *
from game_map import *
from game_sound import *
from game_hud import *
from game_menu import *
from myimg import *
        
def savegame(map, filename):
    """Save the game data for later load"""

    filename = os.path.join(config.confdir, filename)

    try:
        f = open(filename, "wb")

        pickleio.dump(map.mapfile, f)
        pickleio.dump(map.viewport, f)

        pickleio.dump(map.playerchar.screenrect, f)
        pickleio.dump(map.playerchar.begscreenrect, f)
        pickleio.dump(map.playerchar.maprect, f)
        pickleio.dump(map.playerchar.begmaprect, f)
        pickleio.dump(map.playerchar.boundrect, f)
        pickleio.dump(map.playerchar.begboundrect, f)
        pickleio.dump(map.playerchar.state, f)
        pickleio.dump(map.playerchar.hitpoints, f)
        pickleio.dump(map.playerchar.xvel, f)
        pickleio.dump(map.playerchar.xtvel, f)
        pickleio.dump(map.playerchar.yvel, f)
        pickleio.dump(map.playerchar.ytvel, f)
        pickleio.dump(map.playerchar.cur_anim, f)
        pickleio.dump(map.playerchar.cur_cel, f)
        pickleio.dump(map.playerchar.dead, f)
        pickleio.dump(map.playerchar.dying, f)
        pickleio.dump(map.playerchar.dodamage, f)
        pickleio.dump(map.playerchar.bulletdamage, f)
        pickleio.dump(map.playerchar.jumprate, f)
        pickleio.dump(map.playerchar.score, f)

        for char in map.charlist:
            pickleio.dump(char.screenrect, f)
            pickleio.dump(char.maprect, f)
            pickleio.dump(char.boundrect, f)
            pickleio.dump(char.state, f)
            pickleio.dump(char.hitpoints, f)
            pickleio.dump(char.xvel, f)
            pickleio.dump(char.xtvel, f)
            pickleio.dump(char.yvel, f)
            pickleio.dump(char.ytvel, f)
            pickleio.dump(char.cur_anim, f)
            pickleio.dump(char.cur_cel, f)
            pickleio.dump(char.dead, f)
            pickleio.dump(char.dying, f)
            pickleio.dump(char.firebonus, f)
            pickleio.dump(char.jumpbonus, f)
            pickleio.dump(char.invulnbonus, f)

        f.close()
    except:
        print("There was an error saving game to file:", filename)

def prefetchload(filename):
    """Fetch the map name for the saved game to be used"""

    filename = os.path.join(config.confdir, filename)

    mapname = None

    try:
        f = open(filename, "rb")
    except:
        print("Unable to open file for map name prefetch:", filename)
        return(None)

    mapname = pickleio.load(f)
    f.close()

    return(mapname)

def loadgame(map, filename):
    """Load saved game"""

    filename = os.path.join(config.confdir, filename)

    try:
        f = open(filename, "rb")
    except:
        print("There was an error loading game from file:", filename)
        return(None)

    mapfile = pickleio.load(f)
    map.viewport = pickleio.load(f)

    map.playerchar.screenrect = pickleio.load(f)
    map.playerchar.begscreenrect = pickleio.load(f)
    map.playerchar.maprect = pickleio.load(f)
    map.playerchar.begmaprect = pickleio.load(f)
    map.playerchar.boundrect = pickleio.load(f)
    map.playerchar.begboundrect = pickleio.load(f)
    map.playerchar.state = pickleio.load(f)
    map.playerchar.hitpoints = pickleio.load(f)
    map.playerchar.xvel = pickleio.load(f)
    map.playerchar.xtvel = pickleio.load(f)
    map.playerchar.yvel = pickleio.load(f)
    map.playerchar.ytvel = pickleio.load(f)
    map.playerchar.cur_anim = pickleio.load(f)
    map.playerchar.cur_cel = pickleio.load(f)
    map.playerchar.dead = pickleio.load(f)
    map.playerchar.dying = pickleio.load(f)
    map.playerchar.dodamage = pickleio.load(f)
    map.playerchar.bulletdamage = pickleio.load(f)
    map.playerchar.jumprate = pickleio.load(f)
    map.playerchar.score = pickleio.load(f)

    mainhud.pscore = map.playerchar.score    

    for char in map.charlist:
        char.screenrect = pickleio.load(f)
        char.maprect= pickleio.load(f)
        char.boundrect = pickleio.load(f)
        char.state = pickleio.load(f)
        char.hitpoints = pickleio.load(f)
        char.xvel = pickleio.load(f)
        char.xtvel = pickleio.load(f)
        char.yvel = pickleio.load(f)
        char.ytvel = pickleio.load(f)
        char.cur_anim = pickleio.load(f)
        char.cur_cel = pickleio.load(f)
        char.dead = pickleio.load(f)
        char.dying = pickleio.load(f)
        char.firebonus = pickleio.load(f)
        char.jumpbonus = pickleio.load(f)
        char.invulnbonus = pickleio.load(f)

    f.close()

    map.playerchar.airtime = None
    map.checkpoints.reset()

def cutscene(scenefile, screen, wait=0):
    """This shows a cutscene. If wait is non-zero, pause between each frame"""

    background = pygame.Surface(screen.get_size())
    background = background.convert()
    background.fill((0, 0, 0))

    # Add in the full path
    scenefile = os.path.join(config.datadir, scenefile)

    try:
        # Open the scene file and read it in
        f = open(scenefile, "rb")
    except:
        print("Unable to open scene file: ", scenefile)
        return(0);

    # Get the number of entries in the scene file
    entries = pickleio.load(f)

    # Get the next map if there is one
    nextmap = pickleio.load(f)

    # See if the scene says to wait
    scnwait = pickleio.load(f)

    # If the scene says to wait
    if scnwait != None:
        wait = 1

    # This flag is for exit of a wait loop
    endloop = 0

    # For each entry
    for i in range(entries):
        entry = pickleio.load(f)
        image = loadimage(entry)

        # Center the image on the background
        x = (background.get_width() - image.get_width()) // 2
        y = (background.get_height() - image.get_height()) // 2

        # Copy the cutscene image onto the background
        background.blit(image, (x, y))

        screen.blit(background, (0,0))

        pygame.display.flip()

        # If wait has been set
        if wait != 0:

            while(not endloop):
                for event in gamepad.translate(pygame.event.get(), 'scene'):
                    if event.type == QUIT:
                        config.save()
                        pygame.quit()
                        sys.exit()
                    elif event.type == KEYDOWN:
                        if event.key == K_ESCAPE:
                            endloop = 2
                        else:
                            endloop = 1
                # Don't spin a whole CPU core while waiting for a key
                pygame.time.wait(20)
            endloop = 0
 
        # If the endloop flag is set to 2, that means escape the whole scene file
        if endloop == 2:
            break

    f.close()

    return(nextmap)


def resume_held(player, key, move):
    """After a direction key is released, keep moving if the other is still held"""

    if gamepad.held(key) and not player.state['moving_x'] and not player.dying:
        move()

def confirm_quit(screen):
    """Ask before quitting. Returns True to quit"""

    before = screen.copy()

    box = pygame.Rect(0, 0, 250, 100)
    box.center = screen.get_rect().center
    pygame.draw.rect(screen, (0, 0, 0), box)
    pygame.draw.rect(screen, (255, 220, 80), box, 2)

    font = pygame.font.Font(None, 36)
    for text, dy in (("Quit the game?", -20), ("Y = yes    N = no", 20)):
        image = font.render(text, 1, (210, 210, 210))
        screen.blit(image, image.get_rect(center=(box.centerx, box.centery + dy)))

    pygame.display.flip()

    while True:
        for event in gamepad.translate(pygame.event.get(), 'menu'):
            if event.type == QUIT:
                return True
            if event.type == KEYDOWN:
                if event.key in (K_y, K_RETURN, K_KP_ENTER):
                    return True
                if event.key in (K_n, K_ESCAPE, K_BACKSPACE):
                    screen.blit(before, (0, 0))
                    return False
        pygame.time.wait(20)

# What music we were playing last time.
oldmusic = None
map1 = map_base()
paused = 0

def main():

    global map1, paused, oldmusic

    # Whether to run main() again on exit, i.e. to start a new game
    reload = 0

    # Now that the config is loaded, set all of the keys
    #keyup = config.key('Up') -- we don't actually need
    keydown = config.key('Kneel')
    keyleft = config.key('Left')
    keyright = config.key('Right')
    keyjump = config.key('Jump')
    keyfire = config.key('Fire')
    keypause = config.key('Pause')
    keyqquit = config.key('QuickQuit')
    keysave = config.key('QuickSave')
    keyload = config.key('QuickLoad')

    # The window is created once: pygame can't set up a second SCALED window,
    # and main() runs again for "Start New"
    screen = pygame.display.get_surface()

    if screen is None:
        # SCALED draws at the game's own size and stretches it to fit the window or screen
        flags = pygame.SCALED | pygame.RESIZABLE
        if config.fullscreen == 1:
            flags |= FULLSCREEN

        screen = pygame.display.set_mode((config.screenwidth, config.screenheight), flags)

    pygame.display.set_caption('Adventures on Planet Zephulor')
    pygame.mouse.set_visible(0)

    cutscene("startup.scn", screen)

    map1.load(startlevel, viewrect = [ 0, 0, config.screenwidth, config.screenheight])

    mainhud.load('heart.bmp', (10, 4), 'bullet1.bmp', (10, 20), 'eheart.bmp', (10, 460), (550, 455))

    # Setup the menu

    menuw = 256
    menuh = 384
    menux1 = (config.screenwidth - menuw) // 2
    menuy1 = (config.screenheight - menuh) // 2
    menux2 = menux1 + menuw
    menuy2 = menuy1 + menuh
    mainmenu = menu_base(menux1, menuy1, menux2, menuy2, levels=4)

    # Main menu
    mainmenu.additem(0, (menuy1, 32), 'Play', 998)
    mainmenu.additem(0, (menuy1 + 32, 32), 'Start New', 994)
    mainmenu.additem(0, (menuy1 + 64, 32), 'Setup', 1)
    mainmenu.additem(0, (menuy1 + 96, 32), 'Save', 996)
    mainmenu.additem(0, (menuy1 + 128, 32), 'Load', 995)
    mainmenu.additem(0, (menuy1 + 160, 32), 'Fullscreen', 997)
    mainmenu.additem(0, (menuy1 + 192, 32), 'Credits', 993)
    mainmenu.additem(0, (menuy1 + 256, 32), 'Quit', 999)

    # Setup menu
    mainmenu.additem(1, (menuy1, 32), 'Controls', 2)
    mainmenu.additem(1, (menuy1 + 32, 32), 'Sound', 3)
    mainmenu.additem(1, (menuy1 + 96, 32), 'Back', 0)

    # Setup the clock
    clock = pygame.time.Clock()

    # Load the music
    music.load(map1.musicfile)

    # Record the name of the music file
    oldmusic = map1.musicfile

    # Set the volume for music
    music.setvol(config.musicvol)
    entsfxlist.setvol(config.soundvol)

    # Load up the pause image
    pauseimg = myimg.loadimage('pause.bmp', colorkey=-1)
    pausex = 0
    pausey = 0
    pausex = pauseimg.get_width()
    pausey = pauseimg.get_height()
    pausex = (config.screenwidth - pausex) // 2
    pausey = (config.screenheight - pausey) // 2

    keyflag = 0
    quit = 0
    menu = 0
    

    if config.firstrun == 1:
        cutscene('intro.scn', screen, wait=1)

    music.play()

    def ask_quit():
        """Quit if the player confirms"""
        nonlocal quit

        if confirm_quit(screen):
            quit = 1
        else:
            # Releases that happened while the question was up were swallowed
            for key in (keydown, keyleft, keyright, keyjump):
                if not gamepad.held(key):
                    pygame.event.post(pygame.event.Event(KEYUP, key=key))

    def close_menu():
        nonlocal menu

        menu = 0

        # Hide the mouse
        pygame.mouse.set_visible(0)

    def menu_action(result):
        """Carry out a chosen menu item"""
        global map1
        nonlocal quit, reload

        # Quit if result is 999
        if result == 999:
            ask_quit()
        # Else, leave menu
        elif result == 998:
            close_menu()
        elif result == 997:
            if config.fullscreen == 0:
                config.fullscreen = 1
            else:
                config.fullscreen = 0

            try:
                pygame.display.toggle_fullscreen()
            except pygame.error:
                print("Can't switch now; the setting applies the next time the game starts")
            close_menu()
        elif result == 996:
            cutscene("save.scn", screen)
            savegame(map1, "001.sav")
            close_menu()

        elif result == 995:
            cutscene("load.scn", screen)

            # Get the name of the map that is used in the load file
            mapname = prefetchload("001.sav")

            if mapname != None:
                # If the map name does not match the current map, load the map in question
                if not map1.mapfile == mapname:
                    del map1
                    map1 = map_base()
                    map1.load(mapname, viewrect = [ 0, 0, config.screenwidth, config.screenheight ])
                    music.load(map1.musicfile)
                    # Set the volume for music
                    music.setvol(config.musicvol)

                # Now load the game
                loadgame(map1, "001.sav")

            close_menu()

        # This will reload the game at the beginning.
        elif result == 994:
            reload = 1
            quit = 1

        elif result == 993:
            close_menu()
            cutscene('credits.scn', screen)

        # Volume may have changed, reload it
        music.setvol(config.musicvol)
        entsfxlist.setvol(config.soundvol)

    while not quit:
    
        clock.tick(config.gamespeed)

        music.loop()
    
        for event in gamepad.translate(pygame.event.get(), 'menu' if menu else 'game'):
            if event.type == QUIT:
                quit = 1
            elif event.type == KEYDOWN:

                if mainmenu.waiting:
                    # This prevents the user from overriding the menu key, i.e. they can't assign escape
                    if event.key != K_ESCAPE and not getattr(event, 'pad', False):
                        mainmenu.getinput(event.key)

                        # Reset the key mappings
                        #keyup = config.key('Up') -- We don't actually need
                        keydown = config.key('Kneel')
                        keyleft = config.key('Left')
                        keyright = config.key('Right')
                        keyjump = config.key('Jump')
                        keyfire = config.key('Fire')
                        keypause = config.key('Pause')
                        keyqquit = config.key('QuickQuit')
                        keysave = config.key('QuickSave')
                        keyload = config.key('QuickLoad')

                elif menu:
                    # Arrows, Enter and Backspace drive the menu; the game gets no keys
                    if event.key == K_ESCAPE:
                        close_menu()
                    elif event.key == keyqquit:
                        ask_quit()
                    elif event.key == K_UP:
                        mainmenu.move(-1)
                    elif event.key == K_DOWN:
                        mainmenu.move(1)
                    elif event.key == K_LEFT:
                        mainmenu.adjust(-0.1)
                        menu_action(mainmenu.menulevel)
                    elif event.key == K_RIGHT:
                        mainmenu.adjust(0.1)
                        menu_action(mainmenu.menulevel)
                    elif event.key in (K_RETURN, K_KP_ENTER, K_SPACE):
                        menu_action(mainmenu.activate(getattr(event, 'pad', False)))
                    elif event.key == K_BACKSPACE:
                        menu_action(mainmenu.back())

                else:
                    if event.key == keypause:
                        # Pause/Unpause
                        if paused == 0:
                            paused = 1
                        else:
                            paused = 0
    
                    # Show the menu
                    if event.key == K_ESCAPE:
                        menu = 1

                        # Reset the menu to the first level
                        mainmenu.menulevel = 0
                        mainmenu.selected = 0

                        # Make the mouse visible
                        pygame.mouse.set_visible(1)

                    # Pressing this key means quick quit
                    if event.key == keyqquit:
                        ask_quit()

                    # Only allow the player to do things if we are not paused
                    if not paused:
                        #if event.key == keyup: -- un-needed
                        #    pass
                        if event.key == keydown:
                            map1.playerchar.kneel_on()
                        elif event.key == keyleft:
                            map1.playerchar.left_on()
                        elif event.key == keyright:
                            map1.playerchar.right_on()
                        elif event.key == keyjump:
                            map1.playerchar.jump_on()
                            map1.playerchar.jumpkey = 1
                        elif event.key == keyfire:
                            map1.playerchar.addbullet()
                        elif event.key == keysave:
                            cutscene("save.scn", screen)
                            savegame(map1, "000.sav")
                        elif event.key == keyload:
                            cutscene("load.scn", screen)

                            # Get the name of the map that is used in the load file
                            mapname = prefetchload("000.sav")

                            # Make sure that we were able to load the save file
                            if mapname != None:
                                # If the map name does not match the current map, load the map in question
                                if not map1.mapfile == mapname:
                                    del map1
                                    map1 = map_base()
                                    map1.load(mapname, viewrect = [ 0, 0, config.screenwidth, config.screenheight ])
                                    if not map1.musicfile == oldmusic:
                                        oldmusic = map1.musicfile
                                        music.load(map1.musicfile)
                                        # Set the volume for music
                                        music.setvol(config.musicvol)
                                
                                # Now load the game    
                                loadgame(map1, "000.sav")

            elif event.type == KEYUP:
                #if event.key == keyup: -- Un-needed
                #    pass
                if event.key == keydown:
                    map1.playerchar.kneel_off()
                if event.key == keyleft:
                    map1.playerchar.left_off()
                    resume_held(map1.playerchar, keyright, map1.playerchar.right_on)
                if event.key == keyright:
                    map1.playerchar.right_off()
                    resume_held(map1.playerchar, keyleft, map1.playerchar.left_on)
                if event.key == keyjump:
                    map1.playerchar.jump_off()
                    map1.playerchar.jumpkey = 0

            elif event.type == MOUSEBUTTONDOWN:
                if menu != 0:
                    menu_action(mainmenu.getclick(pygame.mouse.get_pos()))

            elif event.type == MOUSEMOTION:
                if menu != 0:
                    mainmenu.hover(event.pos)

            elif event.type == MOUSEBUTTONUP:
                pass

        if not quit:
            if not paused and not menu:
                # Handle messages
                if map1.state == 3:
                    cutscene("load.scn", screen)

                    # Record next map name
                    nextmap = map1.nextmap

                    # Record player stats
                    hp = map1.playerchar.hitpoints
                    bdmg = map1.playerchar.bulletdamage
                    ddmg = map1.playerchar.dodamage

                    # If the next map is a scene, play it instead, returning the next map to load
                    stringlen = len(nextmap)
                    if nextmap[stringlen - 3: stringlen] == "scn":
                        nextmap = cutscene(nextmap, screen)

                    if nextmap != None:
                        del map1
                        map1 = map_base()
                        result = map1.load(nextmap, viewrect = [ 0, 0, config.screenwidth, config.screenheight ])
                        if not map1.musicfile == oldmusic:
                            oldmusic = map1.musicfile
                            music.load(map1.musicfile)
                            # Set the volume for music
                            music.setvol(config.musicvol)
                        
                        # Give the player whatever hit point level had in last level
                        map1.playerchar.hitpoints = hp
                        map1.playerchar.bulletdamage = bdmg
                        map1.playerchar.dodamage = ddmg
                    else:
                        quit = 1

                    continue
        
                map1.sync()
                
                # Make a list of tiles for map draw and coldet routines
                map1.makelist()
            
                # Draw the map to the screen
                map1.draw(screen)
        
                # Draw the hud to the screen
                mainhud.draw(screen)
    
            if paused:
                screen.blit(pauseimg, (pausex, pausey))
        
            if menu:
                mainmenu.draw(screen)
    
            pygame.display.flip()

    # After quit, cleanup
    config.save()

    if quit and not reload:
        #savegame(map1, "002.sav")
        #cutscene("exit.scn", screen, wait=1)
        pass

    return(reload)

while main():
    pass
