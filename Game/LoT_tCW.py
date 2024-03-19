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
gameState = 1
currentTrack = 'The-White-Lion.mp3'
pygame.mixer.music.load('Music/' + currentTrack)
pygame.mixer.music.play(-1)

windowWidth, windowHeight = pygame.display.get_surface().get_size()


# Game States:
# 0 - Main Loop
# 1 - Main Menu
def updateGameState(state):
    if state == 0:
        return
    elif state == 1:
        mainMenu()


def playMusic(filename):
    if filename == currentTrack:
        return
    else:
        pygame.mixer.music.load('Music/' + filename)
        pygame.mixer.music.play(-1)


def mainMenu():
    global running
    playMusic('The-White-Lion.mp3')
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

    # Credits
    credit = text(windowWidth / 30).render('Credits', False, 'White')
    credit_tb = credit.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + 3 * int(windowHeight / 10)))
    screen.blit(credit, credit_tb)
    if credit_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', credit_tb.inflate(10, 10), border_radius=3)
        credit = text(windowWidth / 30).render('Credits', False, 'White')
        settings_tb = credit.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + 3 * int(windowHeight / 10)))
        screen.blit(credit, settings_tb)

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
            pygame.mixer.music.stop()
            running = False


while running:
    windowWidth, windowHeight = pygame.display.get_surface().get_size()
    updateGameState(gameState)
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.mixer.music.stop()
            running = False

    # fill the screen with a color to wipe away anything from last frame

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()
