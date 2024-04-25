import pygame
from pygame.locals import *
import unit


class Army:
    def __init__(self, index, color):
        self.index = index
        self.color = color


armies = {"Humans": Army(0, Color(17, 45, 89)), "Elves": Army(1, Color(191, 155, 48)),
          "Dwarves": Army(2, Color(64, 64, 64)), "Orcs": Army(3, Color(66, 138, 42)),
          "Beasts": Army(4, Color(157, 35, 58)), "Monsters": Army(5, Color(68, 56, 84)),
          "None": Army(6, Color(128, 128, 128))}
