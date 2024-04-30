import pygame
from pygame.locals import *
from font import *
import numpy as np
from PIL import Image
import battleMap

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
        self.frame1 = pygame.image.load('Assets/Sprite_Sheets/Actions/' + file + '/1.png').convert_alpha()
        self.frame2 = pygame.image.load('Assets/Sprite_Sheets/Actions/' + file + '/2.png').convert_alpha()
        self.frame3 = pygame.image.load('Assets/Sprite_Sheets/Actions/' + file + '/3.png').convert_alpha()
        self.frame4 = pygame.image.load('Assets/Sprite_Sheets/Actions/' + file + '/4.png').convert_alpha()
        self.frame5 = pygame.image.load('Assets/Sprite_Sheets/Actions/' + file + '/5.png').convert_alpha()

    def playAnimation(self, spaces, frame, maps, heal=False):
        animationSurface = maps.copy()
        animationSurface.fill(Color(0, 0, 0, 0))
        frames = []
        frame1 = pygame.transform.scale(self.frame1, (animationSurface.get_width() / 15, animationSurface.get_width() / 15))
        frames.append(frame1)
        frame2 = pygame.transform.scale(self.frame2, (animationSurface.get_width() / 15, animationSurface.get_width() / 15))
        frames.append(frame2)
        frame3 = pygame.transform.scale(self.frame3, (animationSurface.get_width() / 15, animationSurface.get_width() / 15))
        frames.append(frame3)
        frame4 = pygame.transform.scale(self.frame4, (animationSurface.get_width() / 15, animationSurface.get_width() / 15))
        frames.append(frame4)
        frame5 = pygame.transform.scale(self.frame5, (animationSurface.get_width() / 15, animationSurface.get_width() / 15))
        frames.append(frame5)
        for space in spaces:
            x, y = space
            if battleMap.theMap[x][y].troop:
                box = frames[frame].get_rect(center=(animationSurface.get_width() / 33 * (x - 0.5), animationSurface.get_height() / 33 * (y - 1)))
                animationSurface.blit(frames[frame], box)
        return animationSurface
