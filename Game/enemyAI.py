import time
import pygame
from pygame.locals import *
import battleMap
import unit
import action
import random
import army
import font

screen = None
cameraCenter = 0
chosenAction = None
effectFrame = 0
effectSpaces = {}
state = 0
troopMap = None
currentUnit = None
damageScreen = None


def findNearest(ally):
    global currentUnit
    global effectSpaces
    global state
    global chosenAction
    global damageScreen
    options = []
    for space in action.getArea(currentUnit.currentX, currentUnit.currentY, chosenAction.range):
        x, y = space
        if battleMap.theMap[x][y].troop:
            if ally and battleMap.theMap[x][y].troop.allegiance == currentUnit.allegiance:
                if battleMap.theMap[x][y].troop.stats['health'] != battleMap.theMap[x][y].troop.maxHealth:
                    options.append((x, y))
            elif not ally and battleMap.theMap[x][y].troop.allegiance != currentUnit.allegiance:
                options.append((x, y))
            else:
                continue
    if len(options) > 0:
        chosen = random.choice(options)
        x, y = chosen
        if abs(currentUnit.currentX - x) > abs(currentUnit.currentY - y):
            if currentUnit.currentX > x:
                currentUnit.facing = 1
            elif currentUnit.currentX < x:
                currentUnit.facing = 2
        elif abs(currentUnit.currentX - x) < abs(currentUnit.currentY - y):
            if currentUnit.currentY > y:
                currentUnit.facing = 3
            elif currentUnit.currentY < y:
                currentUnit.facing = 0
        effectSpaces = action.getArea(x, y, chosenAction.area)
        state = 1
        damageScreen = troopMap.copy()
    else:
        if currentUnit.moved:
            state = 2
        else:
            moveRandom()


def moveRandom():
    global currentUnit
    options = {}
    moves = {}
    moves.update(currentUnit.getNextMoves())
    for move in moves:
        if moves[move][0]:
            x, y = move
            options.update({move: int(abs(currentUnit.currentX - x) + abs(currentUnit.currentY - y))})
    if len(options) > 0:
        maxMovement = max(options.values())
        moving = []
        for move in options:
            if options[move] == maxMovement:
                moving.append(move)
        chosen = random.choice(moving)
        x, y = chosen
        if abs(currentUnit.currentX - x) > abs(currentUnit.currentY - y):
            if currentUnit.currentX > x:
                currentUnit.facing = 1
            elif currentUnit.currentX < x:
                currentUnit.facing = 2
        elif abs(currentUnit.currentX - x) < abs(currentUnit.currentY - y):
            if currentUnit.currentY > y:
                currentUnit.facing = 3
            elif currentUnit.currentY < y:
                currentUnit.facing = 0
        battleMap.updatePosition(currentUnit.currentX, currentUnit.currentY, x, y)
    currentUnit.moved = True


def playEffect():
    global currentUnit
    global effectFrame
    global chosenAction
    global effectSpaces
    global state
    global damageScreen
    effectFrame += 1
    if effectFrame < 60:
        screen.blit(chosenAction.actionSprite.playAnimation(effectSpaces, int(effectFrame / 12), troopMap, heal=chosenAction.damage <= 0), (0, cameraCenter))
    elif effectFrame == 60:
        damageScreen = chosenAction.doAction(effectSpaces, currentUnit, troopMap)
    elif effectFrame < 120:
        screen.blit(damageScreen, (0, cameraCenter))
    else:
        state = 2


def takeTurn(currUnit, display, center, maps):
    global currentUnit
    currentUnit = currUnit
    global screen
    screen = display
    global cameraCenter
    cameraCenter = center
    global troopMap
    troopMap = maps
    global chosenAction
    global effectSpaces
    global effectFrame
    global state
    global damageScreen
    # Choose attack or ability

    unitName_B = font.text(screen.get_width() / 30).render(currentUnit.name, False, 'Black')
    unitName_tb_B = unitName_B.get_rect(
        center=(int(screen.get_width() / 2) + int(screen.get_width() / 512),
                int(screen.get_height() / (8 / 7)) + int(screen.get_width() / 64) + int(screen.get_width() / 512)))
    unitName = font.text(screen.get_width() / 30).render(currentUnit.name, False, 'White')
    unitName_tb = unitName.get_rect(
        center=(int(screen.get_width() / 2), int(screen.get_height() / (8 / 7)) + int(screen.get_width() / 64)))
    pygame.draw.rect(screen, army.armies[currentUnit.allegiance].color,
                     unitName_tb.inflate(int(screen.get_width() / 128), int(screen.get_width() / 128)),
                     border_radius=int(screen.get_width() / 100))
    screen.blit(unitName_B, unitName_tb_B)
    screen.blit(unitName, unitName_tb)
    if state == 0:
        if chosenAction is None:
            choices = [0, 1, 2, 3, 4, 5]
            choose = random.choice(choices)
            if choose == 0:
                chosenAction = currentUnit.abilityAction
            elif choose < 3:
                if currentUnit.abilityAction.damage > 0:
                    chosenAction = currentUnit.abilityAction
                else:
                    chosenAction = currentUnit.attackAction
            else:
                chosenAction = currentUnit.attackAction
        if chosenAction.range > 0:
            findNearest(chosenAction.damage < 0)
        else:
            if chosenAction.damage < 0 and currentUnit.stats['health'] == currentUnit.maxHealth:
                chosenAction = currentUnit.attackAction
            else:
                effectSpaces = {(currentUnit.currentX, currentUnit.currentY)}
                state = 1
                damageScreen = troopMap.copy()
    elif state == 1:
        playEffect()
    else:
        currentUnit.moved = False
        screen = None
        cameraCenter = 0
        chosenAction = None
        effectFrame = 0
        effectSpaces = {}
        state = 0
        troopMap = None
        currentUnit = None
        damageScreen = None
        battleMap.nextTroop()
    # Find nearest enemy to attack
    # if you can't find one, move and try again
