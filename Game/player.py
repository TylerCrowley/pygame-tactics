import pygame
from pygame.locals import *
import army

allPlayers = []


def isAvailable(faction):
    for player in allPlayers:
        if player.faction == faction:
            return False
    return True


class Player:
    def __init__(self, faction, controller, ready):
        self.faction = faction
        self.controller = controller
        # 0 - Player
        # 1 - AI
        # 2 - None
        self.ready = ready
        self.standing = 9
        allPlayers.append(self)
