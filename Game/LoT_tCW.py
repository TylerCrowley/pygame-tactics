import pygame
from pygame.locals import *
from font import *
from screenEffects import *
from unit import *
import pandas as pd

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720), RESIZABLE)
pygame.display.set_caption('Legends of Threnor: The Chaos Wars')
pygame.display.set_icon(pygame.image.load('Images/icon.PNG').convert_alpha())
clock = pygame.time.Clock()

units = {}

unitsFile = pd.ExcelFile('units.xls').parse().values.flatten().tolist()
for unit in (zip(*[iter(unitsFile)] * 31)):
    # Add each unit object to the diction, the key is the unitID
    units.update({unit[0]: Unit(unit[1:])})

print(units)

running = True
dt = 0
currentFrame = 1
gameState = 1
currentTrack = 'The-White-Lion.mp3'
pygame.mixer.music.load('Music/' + currentTrack)
pygame.mixer.music.play(-1)

select_sound = pygame.mixer.Sound('Assets/Sounds/select.mp3')
hover_sound = pygame.mixer.Sound('Assets/Sounds/hover.mp3')
hovering = False

windowWidth, windowHeight = pygame.display.get_surface().get_size()


def updateGameState(state):
    # Game States:
    # 0 - Main Loop
    # 1 - Main Menu
    # 2 - Available Units
    if state == 0:
        return
    elif state == 1:
        mainMenu()
    elif state == 2:
        chooseSide()


def playMusic(filename):
    if filename == currentTrack:
        return
    else:
        pygame.mixer.music.load('Music/' + filename)
        pygame.mixer.music.play(-1)


def showMenuButton():
    global gameState

    menuButton = text(windowWidth / 40).render('Main Menu', False, 'Black')
    menuButton_tb = menuButton.get_rect(center=(int(windowWidth / 15) + int(windowWidth / 512), windowHeight - int(windowHeight / 50) + int(windowWidth / 512)))
    screen.blit(menuButton, menuButton_tb)

    menuButton = text(windowWidth / 40).render('Main Menu', False, 'White')
    menuButton_tb = menuButton.get_rect(center=(windowWidth/15, windowHeight - windowHeight/50))
    screen.blit(menuButton, menuButton_tb)
    if menuButton_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', menuButton_tb.inflate(10, 10), border_radius=3)
        menuButton = text(windowWidth / 40).render('Main Menu', False, 'White')
        menuButton_tb = menuButton.get_rect(center=(windowWidth / 15, windowHeight - windowHeight / 50))
        screen.blit(menuButton, menuButton_tb)
        if pygame.mouse.get_pressed()[0]:
            pygame.mixer.Sound.play(select_sound)
            gameState = 1
            fade(screen, 'Images/MainMenu3.jpg')
            return


def mainMenu():
    global running
    global gameState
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
        if pygame.mouse.get_pressed()[0]:
            print(units)

    # Available Units
    availableUnits = text(windowWidth / 30).render('Available Units', False, 'White')
    availableUnits_tb = availableUnits.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + 2 * int(windowHeight / 10)))
    screen.blit(availableUnits, availableUnits_tb)
    if availableUnits_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', availableUnits_tb.inflate(10, 10), border_radius=3)
        availableUnits = text(windowWidth / 30).render('Available Units', False, 'White')
        availableUnits_tb = availableUnits.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + 2 * int(windowHeight / 10)))
        screen.blit(availableUnits, availableUnits_tb)
        if pygame.mouse.get_pressed()[0]:
            pygame.mixer.Sound.play(select_sound)
            gameState = 2
            fade(screen, 'Images/SideSplit.png')
            return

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
            fadeout(screen)
            running = False
            return


def chooseSide():
    sidesScreen = pygame.image.load('Images/SideSplit.png').convert_alpha()
    sidesScreen = pygame.transform.scale(sidesScreen, (windowWidth, windowHeight))
    screen.blit(sidesScreen, (0, 0))

    chooseYourSide = text(windowWidth / 15).render('Choose your side', False, 'Black')
    chooseYourSide_tb = chooseYourSide.get_rect(center=(int(windowWidth / 2) + int(windowWidth / 256), int(windowHeight / 10) + int(windowWidth / 256)))
    screen.blit(chooseYourSide, chooseYourSide_tb)

    if currentFrame % 30 < 15:
        chooseYourSide = text(windowWidth / 15).render('Choose your side', False, 'White')
        chooseYourSide_tb = chooseYourSide.get_rect(center=(int(windowWidth / 2), int(windowHeight / 10)))
        screen.blit(chooseYourSide, chooseYourSide_tb)
    else:
        chooseYourSide = text(windowWidth / 15).render('Choose your side', False, (175, 175, 175))
        chooseYourSide_tb = chooseYourSide.get_rect(center=(int(windowWidth / 2), int(windowHeight / 10)))
        screen.blit(chooseYourSide, chooseYourSide_tb)

    threnorSide = text(windowWidth / 25).render('Threnor Alliance', False, 'Black')
    threnorSide_tb = threnorSide.get_rect(center=(int(windowWidth / 5) + int(windowWidth / 512), int(windowHeight / 2) + int(windowWidth / 512)))
    screen.blit(threnorSide, threnorSide_tb)

    threnorSide = text(windowWidth / 25).render('Threnor Alliance', False, 'White')
    threnorSide_tb = threnorSide.get_rect(center=(int(windowWidth / 5), int(windowHeight / 2)))
    screen.blit(threnorSide, threnorSide_tb)
    if threnorSide_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', threnorSide_tb.inflate(10, 10), border_radius=3)
        threnorSide = text(windowWidth / 25).render('Threnor Alliance', False, 'White')
        threnorSide_tb = threnorSide.get_rect(center=(int(windowWidth / 5), int(windowHeight / 2)))
        screen.blit(threnorSide, threnorSide_tb)
        if pygame.mouse.get_pressed()[0]:
            pygame.mixer.Sound.play(select_sound)

    chaosSide = text(windowWidth / 25).render('Legions of Chaos', False, 'Black')
    chaosSide_tb = chaosSide.get_rect(center=(windowWidth - int(windowWidth / 5) + int(windowWidth / 512), int(windowHeight / 2) + int(windowWidth / 512)))
    screen.blit(chaosSide, chaosSide_tb)

    chaosSide = text(windowWidth / 25).render('Legions of Chaos', False, 'White')
    chaosSide_tb = chaosSide.get_rect(center=(windowWidth - int(windowWidth / 5), int(windowHeight / 2)))
    screen.blit(chaosSide, chaosSide_tb)
    if chaosSide_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', chaosSide_tb.inflate(10, 10), border_radius=3)
        chaosSide = text(windowWidth / 25).render('Legions of Chaos', False, 'White')
        chaosSide_tb = chaosSide.get_rect(center=(windowWidth - int(windowWidth / 5), int(windowHeight / 2)))
        screen.blit(chaosSide, chaosSide_tb)
        if pygame.mouse.get_pressed()[0]:
            pygame.mixer.Sound.play(select_sound)

    showMenuButton()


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
    currentFrame += 1

pygame.quit()
