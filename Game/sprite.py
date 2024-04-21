import pygame
from pygame.locals import *
from font import *
import numpy as np
from PIL import Image

windowWidth = 1280
windowHeight = 720


def updateWindowSize(width, height):
    global windowWidth
    global windowHeight
    windowWidth = width
    windowHeight = height
    UnitSprite.spriteScale = int(windowWidth / 640)


class UnitSprite:
    spriteScale = int(windowWidth / 640)
    spriteWidth = 26
    spriteHeight = 36

    def __init__(self, file):
        self.file = file
        self.sheet = pygame.image.load(file).convert_alpha()

    def getSpriteAt(self, x, y, w=3, h=4, s=spriteScale):
        # x -> Column
        # y -> Row
        # w -> Number of columns
        # h -> Number of rows
        spriteWidth = int(self.sheet.get_width() / w)
        spriteHeight = int(self.sheet.get_height() / h)
        sprite = pygame.Surface((spriteWidth, spriteHeight))
        sprite.set_colorkey((0, 0, 0))
        sprite.blit(self.sheet, (0, 0), (y * spriteWidth, x * spriteHeight, spriteWidth, spriteHeight))
        sprite = pygame.transform.scale(sprite, (self.spriteWidth, self.spriteHeight))
        sprite = pygame.transform.scale_by(sprite, s)
        return sprite


class ActionSprite:

    def __init__(self, file):
        self.thing = file
