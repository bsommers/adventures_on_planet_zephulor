#!/bin/env python
"""maploadtool.py

   A command line map data editor

   Adventures on Planet Zephulor by Aaron Hachez. 

   All code, artwork, and sound copyright 2003, Aaron Hachez.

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

import ast, pickleio, sys

class mapbase:

    filename = None

    width = None
    height = None
    tilewidth = None
    tileheight = None
    tilefile = None
    maplist = None
    mapdata = None
    chardata = None
    nextmaplist = None
    bgtag = None
    musicfile = None

    def load(self, filename):
        self.filename = filename

        f = open(self.filename, "rb")
        self.width = pickleio.load(f)
        self.height = pickleio.load(f)
        self.tilewidth = pickleio.load(f)
        self.tileheight = pickleio.load(f)
        self.tilefile = pickleio.load(f)
        self.maplist = pickleio.load(f)
        self.mapdata = pickleio.load(f)
        self.chardata = pickleio.load(f)
        self.nextmaplist = pickleio.load(f)
        self.bgtag = pickleio.load(f)
        self.musicfile = pickleio.load(f)
        f.close()

    def list(self):
        print("width  ", self.width)
        print("height  ", self.height)
        print("tilewidth  ", self.tilewidth)
        print("tileheight  ", self.tileheight)
        print("tilefile  ", self.tilefile)
        #print "maplist  ", self.maplist
        #print "mapdata  ", self.mapdata
        print("chardata  ", self.chardata)
        print("nextmaplist  ", self.nextmaplist)
        print("bgtag  ", self.bgtag)
        print("musicfile  ", self.musicfile)


    def save(self):
        f = open(self.filename, "wb")
        pickleio.dump(self.width, f)
        pickleio.dump(self.height, f)
        pickleio.dump(self.tilewidth, f)
        pickleio.dump(self.tileheight, f)
        pickleio.dump(self.tilefile, f)
        pickleio.dump(self.maplist, f)
        pickleio.dump(self.mapdata, f)
        pickleio.dump(self.chardata, f)
        pickleio.dump(self.nextmaplist, f)
        pickleio.dump(self.bgtag, f)
        pickleio.dump(self.musicfile, f)
        f.close() 

map = mapbase()

show = 0
save = 0

width = None
height = None
tilewidth = None
tileheight = None
tilefile = None
chardata = None
nextmaplist = None
bgtag = None
musicfile = None

mapname = None

for item in sys.argv:
    if item == "--show":
        show = 1
    elif item == "--save":
        save = 1
    elif item.find("--width=") > -1:
        array = item.split("=")
        width =  int(array[1])
    elif item.find("--height=") > -1:
        array = item.split("=")
        height =  int(array[1])
    elif item.find("--tilewidth=") > -1:
        array = item.split("=")
        tilewidth =  int(array[1])
    elif item.find("--tileheight=") > -1:
        array = item.split("=")
        tileheight =  int(array[1])
    elif item.find("--tilefile=") > -1:
        array = item.split("=")
        tilefile = array[1]
    elif item.find("--chardata=") > -1:
        array = item.split("=")
        chardata = ast.literal_eval(array[1])
    elif item.find("--nextmaplist=") > -1:
        array = item.split("=")
        nextmaplist = ast.literal_eval(array[1])
    elif item.find("--bgtag=") > -1:
        array = item.split("=")
        bgtag = array[1]
    elif item.find("--musicfile=") > -1:
        array = item.split("=")
        musicfile = array[1]
    elif item.find("--map=") > -1:
        array = item.split("=")
        mapname = array[1]

if mapname != None:
    map.load(mapname)

    if show:
        map.list()

    if width != None:
        map.width = width
    if height != None:
        map.height = height
    if tilewidth != None:
        map.tilewidth = tilewidth
    if tileheight != None:
        map.tileheight = tileheight
    if tilefile != None:
        map.tilefile = tilefile
    if chardata != None:
        map.chardata = chardata
    if nextmaplist != None:
        map.nextmaplist = nextmaplist
    if bgtag != None:
        map.bgtag = bgtag
    if musicfile != None:
        map.musicfile = musicfile

    if save:
        map.save()
        if show:
            print("""
            After save:
            """)
            map.list()
else:
    print("Usage:", sys.argv[0], """[options...]\n
            --show                    Show map info
            --save                    Save map info
            --map=<string>            Set the map to load

            --width=<string>          Set the map width
            --height=<string>         Set the map height
            --tilewidth=<string>      Set the map tilewidth
            --tileheight=<string>     Set the map tileheight
            --tilefile=<string>       Set the tilefile to use
            --chardata=<string>       Set new char data
            --nextmaplist=<string>    Set next map list
            --bgtag=<string>          Set the backgound image tag
            --musicfile=<string>      Set the music file""")
