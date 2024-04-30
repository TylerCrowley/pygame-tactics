import pygame
from pygame.locals import *
import tile
import random

mapLevels = [
    [9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9],
    [9, 2, 2, 2, 2, 2, 2, 2, 2, 0, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 9],
    [9, 2, 2, 2, 2, 2, 2, 2, 2, 0, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 0, 0, 0, 0, 0, 9],
    [9, 2, 2, 2, 2, 2, 2, 2, 2, 0, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 0, 0, 0, 5, 5, 5, 0, 0, 0, 0, 9],
    [9, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 0, 0, 0, 0, 5, 5, 5, 0, 0, 0, 9],
    [9, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 5, 0, 0, 0, 9],
    [9, 5, 1, 1, 1, 5, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 5, 0, 0, 0, 9],
    [9, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 9],
    [9, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 9],
    [9, 0, 0, 0, 0, 0, 5, 5, 5, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 5, 5, 5, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 5, 5, 5, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 5, 5, 5, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 5, 5, 5, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 5, 5, 5, 1, 1, 1, 5, 0, 0, 5, 5, 5, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 5, 5, 1, 1, 1, 5, 0, 0, 5, 5, 5, 9],
    [9, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 5, 1, 1, 1, 5, 0, 0, 0, 0, 0, 9],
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
    [9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9]
]

theMap = []
troop1 = None
troop2 = None

def createMap(units, p1, p2, p3, p4):
    global theMap
    global mapLevels
    for r in range(len(mapLevels)):
        mapRow = []
        for c in range(len(mapLevels[r])):
            mapRow.append(tile.Tile(level=mapLevels[c][r], troop=None))
        theMap.append(mapRow)
    # Player 1 setup
    if p1.controller < 2:
        theMap[7][17].troop = units[9 * p1.faction.index]
        units[9 * p1.faction.index].currentX = 7
        units[9 * p1.faction.index].currentY = 17
        theMap[5][18].troop = units[9 * p1.faction.index + 1]
        units[9 * p1.faction.index + 1].currentX = 5
        units[9 * p1.faction.index + 1].currentY = 18
        theMap[5][16].troop = units[9 * p1.faction.index + 2]
        units[9 * p1.faction.index + 2].currentX = 5
        units[9 * p1.faction.index + 2].currentY = 16
        theMap[4][15].troop = units[9 * p1.faction.index + 3]
        units[9 * p1.faction.index + 3].currentX = 4
        units[9 * p1.faction.index + 3].currentY = 15
        theMap[4][19].troop = units[9 * p1.faction.index + 4]
        units[9 * p1.faction.index + 4].currentX = 4
        units[9 * p1.faction.index + 4].currentY = 19
        theMap[6][16].troop = units[9 * p1.faction.index + 5]
        units[9 * p1.faction.index + 5].currentX = 6
        units[9 * p1.faction.index + 5].currentY = 16
        theMap[6][18].troop = units[9 * p1.faction.index + 6]
        units[9 * p1.faction.index + 6].currentX = 6
        units[9 * p1.faction.index + 6].currentY = 18
        theMap[3][19].troop = units[9 * p1.faction.index + 7]
        units[9 * p1.faction.index + 7].currentX = 3
        units[9 * p1.faction.index + 7].currentY = 19
        theMap[3][15].troop = units[9 * p1.faction.index + 8]
        units[9 * p1.faction.index + 8].currentX = 3
        units[9 * p1.faction.index + 8].currentY = 15
        for i in range(9):
            units[9 * p1.faction.index + i].facing = 2
            units[9 * p1.faction.index + i].currentInitiative = 0
    # Player 2 setup
    if p2.controller < 2:
        theMap[27][17].troop = units[9 * p2.faction.index]
        units[9 * p2.faction.index].currentX = 27
        units[9 * p2.faction.index].currentY = 17
        theMap[29][16].troop = units[9 * p2.faction.index + 1]
        units[9 * p2.faction.index + 1].currentX = 29
        units[9 * p2.faction.index + 1].currentY = 16
        theMap[29][18].troop = units[9 * p2.faction.index + 2]
        units[9 * p2.faction.index + 2].currentX = 29
        units[9 * p2.faction.index + 2].currentY = 18
        theMap[30][19].troop = units[9 * p2.faction.index + 3]
        units[9 * p2.faction.index + 3].currentX = 30
        units[9 * p2.faction.index + 3].currentY = 19
        theMap[30][15].troop = units[9 * p2.faction.index + 4]
        units[9 * p2.faction.index + 4].currentX = 30
        units[9 * p2.faction.index + 4].currentY = 15
        theMap[28][18].troop = units[9 * p2.faction.index + 5]
        units[9 * p2.faction.index + 5].currentX = 28
        units[9 * p2.faction.index + 5].currentY = 18
        theMap[28][16].troop = units[9 * p2.faction.index + 6]
        units[9 * p2.faction.index + 6].currentX = 28
        units[9 * p2.faction.index + 6].currentY = 16
        theMap[31][15].troop = units[9 * p2.faction.index + 7]
        units[9 * p2.faction.index + 7].currentX = 31
        units[9 * p2.faction.index + 7].currentY = 15
        theMap[31][19].troop = units[9 * p2.faction.index + 8]
        units[9 * p2.faction.index + 8].currentX = 31
        units[9 * p2.faction.index + 8].currentY = 19
        for i in range(9):
            units[9 * p2.faction.index + i].facing = 1
            units[9 * p2.faction.index + i].currentInitiative = 0
    # Player 3 setup
    if p3.controller < 2:
        theMap[17][7].troop = units[9 * p3.faction.index]
        units[9 * p3.faction.index].currentX = 17
        units[9 * p3.faction.index].currentY = 7
        theMap[16][5].troop = units[9 * p3.faction.index + 1]
        units[9 * p3.faction.index + 1].currentX = 16
        units[9 * p3.faction.index + 1].currentY = 5
        theMap[18][5].troop = units[9 * p3.faction.index + 2]
        units[9 * p3.faction.index + 2].currentX = 18
        units[9 * p3.faction.index + 2].currentY = 5
        theMap[19][4].troop = units[9 * p3.faction.index + 3]
        units[9 * p3.faction.index + 3].currentX = 19
        units[9 * p3.faction.index + 3].currentY = 4
        theMap[15][4].troop = units[9 * p3.faction.index + 4]
        units[9 * p3.faction.index + 4].currentX = 15
        units[9 * p3.faction.index + 4].currentY = 4
        theMap[18][6].troop = units[9 * p3.faction.index + 5]
        units[9 * p3.faction.index + 5].currentX = 18
        units[9 * p3.faction.index + 5].currentY = 6
        theMap[16][6].troop = units[9 * p3.faction.index + 6]
        units[9 * p3.faction.index + 6].currentX = 16
        units[9 * p3.faction.index + 6].currentY = 6
        theMap[15][3].troop = units[9 * p3.faction.index + 7]
        units[9 * p3.faction.index + 7].currentX = 15
        units[9 * p3.faction.index + 7].currentY = 3
        theMap[19][3].troop = units[9 * p3.faction.index + 8]
        units[9 * p3.faction.index + 8].currentX = 19
        units[9 * p3.faction.index + 8].currentY = 3
        for i in range(9):
            units[9 * p3.faction.index + i].facing = 0
            units[9 * p3.faction.index + i].currentInitiative = 0
    # Player 4 setup
    if p4.controller < 2:
        theMap[17][27].troop = units[9 * p4.faction.index]
        units[9 * p4.faction.index].currentX = 17
        units[9 * p4.faction.index].currentY = 27
        theMap[18][29].troop = units[9 * p4.faction.index + 1]
        units[9 * p4.faction.index + 1].currentX = 18
        units[9 * p4.faction.index + 1].currentY = 29
        theMap[16][29].troop = units[9 * p4.faction.index + 2]
        units[9 * p4.faction.index + 2].currentX = 16
        units[9 * p4.faction.index + 2].currentY = 29
        theMap[15][30].troop = units[9 * p4.faction.index + 3]
        units[9 * p4.faction.index + 3].currentX = 15
        units[9 * p4.faction.index + 3].currentY = 30
        theMap[19][30].troop = units[9 * p4.faction.index + 4]
        units[9 * p4.faction.index + 4].currentX = 19
        units[9 * p4.faction.index + 4].currentY = 30
        theMap[16][28].troop = units[9 * p4.faction.index + 5]
        units[9 * p4.faction.index + 5].currentX = 16
        units[9 * p4.faction.index + 5].currentY = 28
        theMap[18][28].troop = units[9 * p4.faction.index + 6]
        units[9 * p4.faction.index + 6].currentX = 18
        units[9 * p4.faction.index + 6].currentY = 28
        theMap[19][31].troop = units[9 * p4.faction.index + 7]
        units[9 * p4.faction.index + 7].currentX = 19
        units[9 * p4.faction.index + 7].currentY = 31
        theMap[15][31].troop = units[9 * p4.faction.index + 8]
        units[9 * p4.faction.index + 8].currentX = 15
        units[9 * p4.faction.index + 8].currentY = 31
        for i in range(9):
            units[9 * p4.faction.index + i].facing = 3
            units[9 * p4.faction.index + i].currentInitiative = 0


def renderMap(mapSurface, step):
    newSurface = mapSurface.copy()
    for r in range(len(theMap)):
        for c in range(len(theMap[r])):
            if theMap[r][c].troop:
                sprite = theMap[r][c].troop.unitSprite.getSpriteAt(theMap[r][c].troop.facing, step,
                                                                   s=mapSurface.get_width() / 600)
                newSurface.blit(sprite, ((mapSurface.get_width() / (len(theMap) - 2)) * (r - 1.17),
                                         (mapSurface.get_height() / (len(theMap[r]) - 2)) * (c - 2.25)))
    return newSurface


upNext = None
upNow = None
turn = []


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
    troopTotal = 0
    if len(turn) == 0:
        for r in range(len(theMap)):
            for c in range(len(theMap[r])):
                if theMap[r][c].troop:
                    troopTotal += 1
                    theMap[r][c].troop.currentInitiative += theMap[r][c].troop.stats['initiative']
                    if theMap[r][c].troop.currentInitiative >= 50:
                        theMap[r][c].troop.currentInitiative = theMap[r][c].troop.currentInitiative - 50
                        turn.append(theMap[r][c].troop)
        if troopTotal == 2:
            global troop1
            global troop2
            for r in range(len(theMap)):
                for c in range(len(theMap[r])):
                    if theMap[r][c].troop:
                        if not troop1:
                            troop1 = theMap[r][c].troop
                        elif not troop2:
                            troop2 = theMap[r][c].troop
                        else:
                            troop1, troop2 = troop2, troop1
            upNow = troop1
            upNext = troop2
            return upNow, upNext
        if len(turn) > 0:
            random.shuffle(turn)
            upNow = turn.pop()
        if len(turn) > 0:
            upNext = turn.pop()

    if len(turn) > 0:
        return upNow, upNext
    else:
        return advance()


def updatePosition(x1, y1, x2, y2):
    if theMap[x1][y1].troop:
        theMap[x1][y1].troop.currentX = x2
        theMap[x1][y1].troop.currentY = y2
        theMap[x2][y2].troop = theMap[x1][y1].troop
        theMap[x1][y1].troop = None
