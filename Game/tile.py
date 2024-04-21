import pygame
from pygame.locals import *
import army
import unit


class Tile:
    def __init__(self, level, troop):
        self.level = level
        self.troop = troop
