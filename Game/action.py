import pygame
from pygame.locals import *
from font import *
import sprite


class Action:
    def __init__(self, actionVals):
        self.name = actionVals[0]
        self.description = actionVals[1]
        self.actionSprite = sprite.ActionSprite(actionVals[2])
        self.range = actionVals[3]
        self.accuracy = actionVals[4]
        self.damage = actionVals[5]
        self.damageType = actionVals[6]
        self.effect = effectParse(actionVals[7])


def effectParse(effectDescription):
    return effectDescription
