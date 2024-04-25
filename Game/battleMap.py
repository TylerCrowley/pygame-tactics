import pygame
from pygame.locals import *
import tile
import random


mapLevels = [
    [9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9],
    [9, 2, 2, 2, 2, 2, 2, 2, 2, 0, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 0, 0, 0, 0, 0, 9],
    [9, 2, 2, 2, 2, 2, 2, 2, 2, 0, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 0, 0, 0, 5, 5, 5, 0, 0, 0, 0, 9],
    [9, 2, 2, 2, 2, 2, 2, 2, 2, 0, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 0, 0, 0, 0, 5, 5, 5, 0, 0, 0, 9],
    [9, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 5, 0, 0, 0, 9],
    [9, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 5, 0, 0, 0, 9],
    [9, 5, 1, 1, 1, 5, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 9],
    [9, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 9],
    [9, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 5, 9],
    [9, 0, 0, 0, 0, 0, 5, 5, 5, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 5, 5, 5, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 5, 5, 5, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 5, 5, 5, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 5, 5, 5, 1, 1, 1, 5, 0, 0, 5, 5, 5, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 5, 5, 1, 1, 1, 5, 0, 0, 5, 5, 5, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 5, 1, 1, 1, 5, 0, 0, 5, 5, 5, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 0, 0, 0, 0, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 0, 0, 0, 0, 0, 0, 0, 9],
    [9, 0, 0, 0, 0, 0, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 0, 0, 0, 5, 0, 9],
    [9, 0, 0, 0, 0, 0, 5, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 5, 9],
    [9, 0, 0, 0, 0, 0, 5, 5, 5, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 5, 9],
    [9, 0, 0, 0, 0, 0, 5, 5, 5, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 5, 9],
    [9, 0, 0, 0, 0, 0, 5, 5, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 9],
    [9, 0, 0, 0, 0, 5, 5, 5, 5, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 9],
    [9, 0, 0, 0, 0, 5, 5, 5, 5, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 9],
    [9, 0, 0, 0, 0, 0, 5, 0, 5, 0, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 1, 1, 1, 5, 2, 2, 2, 2, 2, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 1, 1, 1, 5, 2, 2, 2, 2, 2, 9],
    [9, 0, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 2, 2, 2, 2, 9],
    [9, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 2, 2, 2, 2, 9],
    [9, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 2, 2, 2, 9],
    [9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9],
]

theMap = []
turn = []


def index_2d(u):
    for r in range(len(theMap)):
        for c in range(len(theMap[r])):
            if theMap[r][c].troop == u:
                return r, c


def createMap(units, p1, p2, p3, p4):
    global theMap
    theMap = mapLevels
    for r in range(len(theMap)):
        for c in range(len(theMap[r])):
            theMap[r][c] = tile.Tile(theMap[r][c], None)
    # Player 1 setup
    if p1.controller < 2:
        theMap[7][17].troop = units[9 * p1.faction.index]
        theMap[5][18].troop = units[9 * p1.faction.index + 1]
        theMap[5][16].troop = units[9 * p1.faction.index + 2]
        theMap[4][15].troop = units[9 * p1.faction.index + 3]
        theMap[4][19].troop = units[9 * p1.faction.index + 4]
        theMap[6][16].troop = units[9 * p1.faction.index + 5]
        theMap[6][18].troop = units[9 * p1.faction.index + 6]
        theMap[3][19].troop = units[9 * p1.faction.index + 7]
        theMap[3][15].troop = units[9 * p1.faction.index + 8]
        for i in range(9):
            units[9 * p1.faction.index + i].facing = 2
            units[9 * p1.faction.index + i].currentInitiative = 0
            x, y = index_2d(units[9 * p1.faction.index + i])
            units[9 * p1.faction.index + i].currentX = x
            units[9 * p1.faction.index + i].currentY = y
    # Player 2 setup
    if p2.controller < 2:
        theMap[27][17].troop = units[9 * p2.faction.index]
        theMap[29][16].troop = units[9 * p2.faction.index + 1]
        theMap[29][18].troop = units[9 * p2.faction.index + 2]
        theMap[30][19].troop = units[9 * p2.faction.index + 3]
        theMap[30][15].troop = units[9 * p2.faction.index + 4]
        theMap[28][18].troop = units[9 * p2.faction.index + 5]
        theMap[28][16].troop = units[9 * p2.faction.index + 6]
        theMap[31][15].troop = units[9 * p2.faction.index + 7]
        theMap[31][19].troop = units[9 * p2.faction.index + 8]
        for i in range(9):
            units[9 * p2.faction.index + i].facing = 1
            units[9 * p2.faction.index + i].currentInitiative = 0
            x, y = index_2d(units[9 * p2.faction.index + i])
            units[9 * p2.faction.index + i].currentX = x
            units[9 * p2.faction.index + i].currentY = y
    # Player 3 setup
    if p3.controller < 2:
        theMap[17][7].troop = units[9 * p3.faction.index]
        theMap[16][5].troop = units[9 * p3.faction.index + 1]
        theMap[18][5].troop = units[9 * p3.faction.index + 2]
        theMap[19][4].troop = units[9 * p3.faction.index + 3]
        theMap[15][4].troop = units[9 * p3.faction.index + 4]
        theMap[18][6].troop = units[9 * p3.faction.index + 5]
        theMap[16][6].troop = units[9 * p3.faction.index + 6]
        theMap[15][3].troop = units[9 * p3.faction.index + 7]
        theMap[19][3].troop = units[9 * p3.faction.index + 8]
        for i in range(9):
            units[9 * p3.faction.index + i].facing = 0
            units[9 * p3.faction.index + i].currentInitiative = 0
            x, y = index_2d(units[9 * p3.faction.index + i])
            units[9 * p3.faction.index + i].currentX = x
            units[9 * p3.faction.index + i].currentY = y
    # Player 4 setup
    if p4.controller < 2:
        theMap[17][27].troop = units[9 * p4.faction.index]
        theMap[18][29].troop = units[9 * p4.faction.index + 1]
        theMap[16][29].troop = units[9 * p4.faction.index + 2]
        theMap[15][30].troop = units[9 * p4.faction.index + 3]
        theMap[19][30].troop = units[9 * p4.faction.index + 4]
        theMap[16][28].troop = units[9 * p4.faction.index + 5]
        theMap[18][28].troop = units[9 * p4.faction.index + 6]
        theMap[19][31].troop = units[9 * p4.faction.index + 7]
        theMap[15][31].troop = units[9 * p4.faction.index + 8]
        for i in range(9):
            units[9 * p4.faction.index + i].facing = 3
            units[9 * p4.faction.index + i].currentInitiative = 0
            x, y = index_2d(units[9 * p4.faction.index + i])
            units[9 * p4.faction.index + i].currentX = x
            units[9 * p4.faction.index + i].currentY = y


def renderMap(mapSurface, step):
    for r in range(len(theMap)):
        for c in range(len(theMap[r])):
            if theMap[r][c].troop:
                sprite = theMap[r][c].troop.unitSprite.getSpriteAt(theMap[r][c].troop.facing, step, s=mapSurface.get_width()/600)
                mapSurface.blit(sprite, ((mapSurface.get_width() / (len(theMap) - 2)) * (r - 1.17), (mapSurface.get_height() / (len(theMap[r]) - 2)) * (c - 2.25)))
    return mapSurface


upNext = None
upNow = None


def nextTroop():
    global turn
    global upNext
    global upNow
    upNow = upNext
    upNext = turn.pop()


def advance():
    global turn
    global upNext
    global upNow
    if len(turn) == 0:
        for r in range(len(theMap)):
            for c in range(len(theMap[r])):
                if theMap[r][c].troop:
                    theMap[r][c].troop.currentInitiative += theMap[r][c].troop.stats['initiative']
                    if theMap[r][c].troop.currentInitiative >= 50:
                        theMap[r][c].troop.currentInitiative = theMap[r][c].troop.currentInitiative % 50
                        turn.append(theMap[r][c].troop)
        if len(turn) > 0:
            random.shuffle(turn)
            upNow = turn.pop()
        if len(turn) > 0:
            upNext = turn.pop()

    if len(turn) > 0:
        return upNow, upNext
    else:
        return advance()
