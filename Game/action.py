import pygame
from pygame.locals import *
from font import *
import sprite
import battleMap


class Action:
    def __init__(self, actionVals):
        self.name = actionVals[0]
        self.actionSprite = sprite.ActionSprite(actionVals[1])
        self.range = int(actionVals[2])
        self.area = int(actionVals[3])
        self.accuracy = int(actionVals[4])
        self.damage = int(actionVals[5])
        self.damageType = actionVals[6]

    def doAction(self, spaces, currentUnit, maps):
        damageSurface = maps.copy()
        damageSurface.fill(Color(0, 0, 0, 0))
        for space in spaces:
            x, y = space
            damageText = None
            if battleMap.theMap[x][y].troop:
                if self.damage > 0:
                    if battleMap.theMap[x][y].troop != currentUnit:
                        dealt = battleMap.theMap[x][y].troop.getDamaged(self.damage, self.accuracy, self.damageType)
                        damageText = text(damageSurface.get_width() / 80).render(str(dealt), False, 'Black')
                else:
                    dealt = battleMap.theMap[x][y].troop.getDamaged(self.damage, self.accuracy, self.damageType)
                    damageText = text(damageSurface.get_width() / 80).render(str(abs(dealt)), False, 'White')
                if damageText:
                    box = damageText.get_rect(center=(damageSurface.get_width() / 33 * (x - 0.5), damageSurface.get_height() / 33 * (y - 1)))
                    damageSurface.blit(damageText, box)
        return damageSurface


def getArea(currentX, currentY, distance):
    spaces = {(currentX, currentY)}
    if distance > 0:
        if currentX > 1:
            spaces.update(getArea(currentX - 1, currentY, distance - 1))
        if currentX < 33:
            spaces.update(getArea(currentX + 1, currentY, distance - 1))
        if currentY > 1:
            spaces.update(getArea(currentX, currentY - 1, distance - 1))
        if currentY < 33:
            spaces.update(getArea(currentX, currentY + 1, distance - 1))
    return spaces

