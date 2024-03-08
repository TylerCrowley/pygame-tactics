import pygame
from pygame.locals import *
from font import *

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720), RESIZABLE)
pygame.display.set_caption('Legends of Threnor: The Chaos Wars')
pygame.display.set_icon(pygame.image.load('Images/icon.PNG').convert_alpha())
clock = pygame.time.Clock()
running = True
dt = 0

def mainMenu():
    global running
    menu = pygame.image.load('Images/MainMenu3.jpg').convert()
    menu = pygame.transform.scale(menu, (windowWidth, windowHeight))
    screen.blit(menu, (0, 0))
    logo = pygame.image.load('Images/Logo_Transparent.PNG').convert_alpha()
    logo = pygame.transform.scale_by(logo, windowWidth / 3000)
    title = logo.get_rect(center=(int(windowWidth / 2), int(windowHeight / 8)))
    screen.blit(logo, title)
    # New Battle
    newBattle = text(windowWidth/30).render('New Battle', False, 'White')
    newBattle_tb = newBattle.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + int(windowHeight / 10)))
    screen.blit(newBattle, newBattle_tb)
    if newBattle_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', newBattle_tb.inflate(10, 10), border_radius=3)
        newBattle = text(windowWidth / 30).render('New Battle', False, 'White')
        newBattle_tb = newBattle.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + int(windowHeight / 10)))
        screen.blit(newBattle, newBattle_tb)
    # Available Units
    availableUnits = text(windowWidth / 30).render('Available Units', False, 'White')
    availableUnits_tb = availableUnits.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + 2 * int(windowHeight / 10)))
    screen.blit(availableUnits, availableUnits_tb)
    if availableUnits_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', availableUnits_tb.inflate(10, 10), border_radius=3)
        availableUnits = text(windowWidth / 30).render('Available Units', False, 'White')
        availableUnits_tb = availableUnits.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + 2 * int(windowHeight / 10)))
        screen.blit(availableUnits, availableUnits_tb)
    # Settings
    settings = text(windowWidth / 30).render('Settings', False, 'White')
    settings_tb = settings.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + 3 * int(windowHeight / 10)))
    screen.blit(settings, settings_tb)
    if settings_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', settings_tb.inflate(10, 10), border_radius=3)
        settings = text(windowWidth / 30).render('Settings', False, 'White')
        settings_tb = settings.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + 3 * int(windowHeight / 10)))
        screen.blit(settings, settings_tb)
    # Quit
    exitGame = text(windowWidth / 30).render('Exit', False, 'White')
    exitGame_tb = exitGame.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + 4 * int(windowHeight / 10)))
    screen.blit(exitGame, exitGame_tb)
    if exitGame_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', exitGame_tb.inflate(10, 10), border_radius=3)
        exitGame = text(windowWidth / 30).render('Exit', False, 'White')
        exitGame_tb = exitGame.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + 4 * int(windowHeight / 10)))
        screen.blit(exitGame, exitGame_tb)
        if pygame.mouse.get_pressed()[0]:
            running = False


while running:
    windowWidth, windowHeight = pygame.display.get_surface().get_size()
    mainMenu()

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
