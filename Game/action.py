import pygame
from pygame.locals import *
from font import *
import sprite


class Action:
    def __init__(self, actionVals):
        self.name = actionVals[0]
        self.actionSprite = sprite.ActionSprite(actionVals[1])
        self.range = int(actionVals[2])
        self.area = int(actionVals[3])
        self.accuracy = int(actionVals[4])
        self.damage = int(actionVals[5])
        self.damageType = actionVals[6]


def effectParse(effectDescription):
    return effectDescription
