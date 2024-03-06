import pygame
from pygame.locals import *

# pygame setup
pygame.init()
pygame.display.set_caption('Legends of Threnor: The Chaos Wars')
screen = pygame.display.set_mode((1280, 720), RESIZABLE)
menu = pygame.image.load('Images/MainMenu3.jpg').convert()
clock = pygame.time.Clock()
running = True
dt = 0
while running:
    windowWidth, windowHeight = pygame.display.get_surface().get_size()
    screen.blit(menu, (0, 0))
    menu = pygame.transform.scale(menu, (windowWidth, windowHeight))
    logo = pygame.image.load('Images/Logo_Transparent.PNG').convert_alpha()
    logo = pygame.transform.scale_by(logo, windowWidth / 3000)
    title = logo.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4)))
    screen.blit(logo, title)

    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()
