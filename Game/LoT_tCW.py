from screenEffects import *
from unit import *
import pandas as pd
import player
import army
from battleMap import *
import enemyAI
import action
from pygame.locals import *
from font import *
import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720), RESIZABLE)
pygame.display.set_caption('Legends of Threnor: The Chaos Wars')
icon = pygame.image.load('Images/icon.PNG').convert_alpha()
pygame.display.set_icon(icon)
clock = pygame.time.Clock()

# Game setup
running = True
dt = 0
currentFrame = 1
gameState = 1
currentTrack = 'The-White-Lion.mp3'
pygame.mixer.music.load('Music/' + currentTrack)
pygame.mixer.music.play(-1)

# Music files
select_sound = pygame.mixer.Sound('Assets/Sounds/select.mp3')
hover_sound = pygame.mixer.Sound('Assets/Sounds/hover.mp3')

# Game map
battleMap = pygame.image.load('Images/SeniorProjectMap.png').convert_alpha()
damageScreen = battleMap.copy()

# Global variables
hovering = False
selectedArmyInspect = 0
selectedUnitInspect = 0
victor = None
manualScreen = 0
checking = False
center = 17
cameraCenter = 17
turnState = 0
steps = [0, 1, 2, 1]
currentStep = steps[0]
gameMap = []
actions = None
effects = {}
effectFrame = 0
windowWidth, windowHeight = pygame.display.get_surface().get_size()

# Units initialization
units = {}
unitsFile = pd.ExcelFile('units.xls').parse().values.flatten().tolist()
for unit in (zip(*[iter(unitsFile)] * 27)):
    # Add each unit object to the diction, the key is the unitID
    units.update({unit[0]: Unit(unit[1:])})

# Player initialization
players = {"Player1": player.Player(army.armies["Humans"], 0, False),
           "Player2": player.Player(army.armies["Elves"], 0, False),
           "Player3": player.Player(army.armies["Orcs"], 0, False),
           "Player4": player.Player(army.armies["Beasts"], 0, False)}


def updateGameState(state):
    # Game States:
    # 0 - Main Loop
    # 1 - Main Menu
    # 2 - Units
    # 3 - Threnor Units
    # 4 - Chaos Units
    # 5 - Player Join
    # 6 - Game Over
    # 7 - Manual
    if state == 0:
        return
    elif state == 1:
        mainMenu()
    elif state == 2:
        chooseSide()
    elif state == 3:
        threnorUnits()
    elif state == 4:
        chaosUnits()
    elif state == 5:
        playerJoin()
    elif state == 6:
        victoryScreen(victor)
    elif state == 7:
        manual()


def playMusic(filename):
    global currentTrack
    if filename == currentTrack:
        return
    else:
        pygame.mixer.fadeout(1000)
        currentTrack = filename
        pygame.mixer.music.load('Music/' + currentTrack)
        pygame.mixer.music.play(-1)


def resetGame():
    global players
    global unitsFile
    players = {"Player1": player.Player(army.armies["Humans"], 0, False),
               "Player2": player.Player(army.armies["Elves"], 0, False),
               "Player3": player.Player(army.armies["Orcs"], 0, False),
               "Player4": player.Player(army.armies["Beasts"], 0, False)}
    for troop in (zip(*[iter(unitsFile)] * 27)):
        units.update({troop[0]: Unit(troop[1:])})


def showMenuButton(check=False):
    global gameState
    global checking
    menuButton = text(windowWidth / 40).render('Main Menu', False, 'Black')
    menuButton_tb = menuButton.get_rect(center=(
        int(windowWidth / 14) + int(windowWidth / 512), windowHeight - int(windowHeight / 50) + int(windowWidth / 512)))
    screen.blit(menuButton, menuButton_tb)
    menuButton = text(windowWidth / 40).render('Main Menu', False, 'White')
    menuButton_tb = menuButton.get_rect(center=(windowWidth / 14, windowHeight - windowHeight / 50))
    screen.blit(menuButton, menuButton_tb)
    if checking:
        pygame.draw.rect(screen, army.armies['None'].color, Rect((int(windowWidth / 3), int(windowHeight / (12 / 5))),
                                                                 (int(windowWidth / 3), int(windowHeight / 6))),
                         border_radius=int(windowWidth / 100))
        areYouSure = text(windowWidth / 40).render('Quit to the menu?', False, 'White')
        areYouSure_tb = areYouSure.get_rect(center=(windowWidth / 2, windowHeight / 2 - windowWidth / 32))
        screen.blit(areYouSure, areYouSure_tb)
        loseProgress = text(windowWidth / 60).render('(Progress will be lost)', False, 'White')
        loseProgress_tb = loseProgress.get_rect(center=(windowWidth / 2, windowHeight / 2 - windowWidth / 64))
        screen.blit(loseProgress, loseProgress_tb)

        noQuit = text(windowWidth / 30).render('No', False, 'White')
        noQuit_tb = noQuit.get_rect(center=(windowWidth / 2 - windowWidth / 12, windowHeight / 2 + windowWidth / 48))
        screen.blit(noQuit, noQuit_tb)
        if noQuit_tb.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, 'Black', noQuit_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                             border_radius=3)
            screen.blit(noQuit, noQuit_tb)
            if pygame.mouse.get_pressed()[0]:
                pygame.mixer.Sound.play(select_sound)
                checking = False
                return
        yesQuit = text(windowWidth / 30).render('Yes', False, 'White')
        yesQuit_tb = yesQuit.get_rect(center=(windowWidth / 2 + windowWidth / 12, windowHeight / 2 + windowWidth / 48))
        screen.blit(yesQuit, yesQuit_tb)
        if yesQuit_tb.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, 'Black', yesQuit_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                             border_radius=3)
            screen.blit(yesQuit, yesQuit_tb)
            if pygame.mouse.get_pressed()[0]:
                pygame.mixer.Sound.play(select_sound)
                checking = False
                resetGame()
                gameState = 1
                fade(screen, 'Images/MainMenu3.jpg')
                return
    if menuButton_tb.collidepoint(pygame.mouse.get_pos()) and not checking:
        pygame.draw.rect(screen, 'Black', menuButton_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=3)
        menuButton = text(windowWidth / 40).render('Main Menu', False, 'White')
        menuButton_tb = menuButton.get_rect(center=(windowWidth / 14, windowHeight - windowHeight / 50))
        screen.blit(menuButton, menuButton_tb)
        if pygame.mouse.get_pressed()[0]:
            pygame.mixer.Sound.play(select_sound)
            if check:
                checking = True
            else:
                gameState = 1
                fade(screen, 'Images/MainMenu3.jpg')
                return


def showBackButton(previousState, previousImage):
    global gameState
    backButton = text(windowWidth / 40).render('Back', False, 'Black')
    backButton_tb = backButton.get_rect(center=(windowWidth - (windowWidth / 27) + int(windowWidth / 512),
                                                windowHeight - int(windowHeight / 50) + int(windowWidth / 512)))
    screen.blit(backButton, backButton_tb)
    backButton = text(windowWidth / 40).render('Back', False, 'White')
    backButton_tb = backButton.get_rect(center=(windowWidth - windowWidth / 27, windowHeight - windowHeight / 50))
    screen.blit(backButton, backButton_tb)
    if backButton_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', backButton_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=3)
        backButton = text(windowWidth / 40).render('Back', False, 'White')
        backButton_tb = backButton.get_rect(center=(windowWidth - windowWidth / 27, windowHeight - windowHeight / 50))
        screen.blit(backButton, backButton_tb)
        if pygame.mouse.get_pressed()[0]:
            pygame.mixer.Sound.play(select_sound)
            gameState = previousState
            fade(screen, previousImage)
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
    newBattle = text(windowWidth / 30).render('New Battle', False, 'White')
    newBattle_tb = newBattle.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + int(windowHeight / 10)))
    screen.blit(newBattle, newBattle_tb)
    if newBattle_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', newBattle_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=int(windowWidth / 425))
        newBattle = text(windowWidth / 30).render('New Battle', False, 'White')
        newBattle_tb = newBattle.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + int(windowHeight / 10)))
        screen.blit(newBattle, newBattle_tb)
        if pygame.mouse.get_pressed()[0]:
            pygame.mixer.Sound.play(select_sound)
            gameState = 5
            fade(screen, 'Images/playerJoin.png')
            return
    # Units
    availableUnits = text(windowWidth / 30).render('Units Overview', False, 'White')
    availableUnits_tb = availableUnits.get_rect(
        center=(int(windowWidth / 2), int(windowHeight / 4) + 2 * int(windowHeight / 10)))
    screen.blit(availableUnits, availableUnits_tb)
    if availableUnits_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', availableUnits_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=int(windowWidth / 425))
        availableUnits = text(windowWidth / 30).render('Units Overview', False, 'White')
        availableUnits_tb = availableUnits.get_rect(
            center=(int(windowWidth / 2), int(windowHeight / 4) + 2 * int(windowHeight / 10)))
        screen.blit(availableUnits, availableUnits_tb)
        if pygame.mouse.get_pressed()[0]:
            pygame.mixer.Sound.play(select_sound)
            gameState = 2
            fade(screen, 'Images/SideSplit.png')
            return
    # Manual
    credit = text(windowWidth / 30).render('Manual', False, 'White')
    credit_tb = credit.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + 3 * int(windowHeight / 10)))
    screen.blit(credit, credit_tb)
    if credit_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', credit_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=int(windowWidth / 425))
        credit = text(windowWidth / 30).render('Manual', False, 'White')
        settings_tb = credit.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + 3 * int(windowHeight / 10)))
        screen.blit(credit, settings_tb)
        if pygame.mouse.get_pressed()[0]:
            pygame.mixer.Sound.play(select_sound)
            gameState = 7
            fade(screen, 'Images/Manual/Manual_' + str(manualScreen) + '.png')
            return
    # Quit
    exitGame = text(windowWidth / 30).render('Exit', False, 'White')
    exitGame_tb = exitGame.get_rect(center=(int(windowWidth / 2), int(windowHeight / 4) + 4 * int(windowHeight / 10)))
    screen.blit(exitGame, exitGame_tb)
    if exitGame_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', exitGame_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=int(windowWidth / 425))
        exitGame = text(windowWidth / 30).render('Exit', False, 'White')
        exitGame_tb = exitGame.get_rect(
            center=(int(windowWidth / 2), int(windowHeight / 4) + 4 * int(windowHeight / 10)))
        screen.blit(exitGame, exitGame_tb)
        if pygame.mouse.get_pressed()[0]:
            pygame.mixer.music.stop()
            fadeOut(screen)
            running = False
            return


def manual():
    global manualScreen
    manualPage = pygame.image.load('Images/Manual/Manual_' + str(manualScreen) + '.png').convert_alpha()
    manualPage = pygame.transform.scale(manualPage, (windowWidth, windowHeight))
    screen.blit(manualPage, (0, 0))
    back = text(windowWidth / 15).render('<', False, 'White')
    back_tb = back.get_rect(center=(windowWidth / 16, windowHeight / (8 / 7)))
    forward = text(windowWidth / 15).render('>', False, 'White')
    forward_tb = forward.get_rect(center=(windowWidth / (16 / 15), windowHeight / (8 / 7)))
    if manualScreen > 0:
        screen.blit(back, back_tb)
        if back_tb.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, 'Black', back_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                             border_radius=int(windowWidth / 425))
            screen.blit(back, back_tb)
            if pygame.mouse.get_pressed()[0]:
                pygame.mixer.music.stop()
                pygame.mouse.set_pos(windowWidth / 2, windowHeight / (8 / 7))
                manualScreen -= 1
    if manualScreen < 9:
        screen.blit(forward, forward_tb)
        if forward_tb.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, 'Black', forward_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                             border_radius=int(windowWidth / 425))
            screen.blit(forward, forward_tb)
            if pygame.mouse.get_pressed()[0]:
                pygame.mixer.music.stop()
                pygame.mouse.set_pos(windowWidth / 2, windowHeight / (8 / 7))
                manualScreen += 1
    showMenuButton()


def chooseSide():
    global gameState
    global selectedArmyInspect
    global selectedUnitInspect
    sidesScreen = pygame.image.load('Images/SideSplit.png').convert_alpha()
    sidesScreen = pygame.transform.scale(sidesScreen, (windowWidth, windowHeight))
    screen.blit(sidesScreen, (0, 0))
    chooseYourSide = text(windowWidth / 15).render('Choose your side', False, 'Black')
    chooseYourSide_tb = chooseYourSide.get_rect(
        center=(int(windowWidth / 2) + int(windowWidth / 256), int(windowHeight / 10) + int(windowWidth / 256)))
    screen.blit(chooseYourSide, chooseYourSide_tb)
    if currentFrame % 30 < 15:
        chooseYourSide = text(windowWidth / 15).render('Choose your side', False, 'White')
        chooseYourSide_tb = chooseYourSide.get_rect(center=(int(windowWidth / 2), int(windowHeight / 10)))
        screen.blit(chooseYourSide, chooseYourSide_tb)
    else:
        chooseYourSide = text(windowWidth / 15).render('Choose your side', False, army.armies["None"].color)
        chooseYourSide_tb = chooseYourSide.get_rect(center=(int(windowWidth / 2), int(windowHeight / 10)))
        screen.blit(chooseYourSide, chooseYourSide_tb)
    threnorSide = text(windowWidth / 25).render('Threnor Alliance', False, 'Black')
    threnorSide_tb = threnorSide.get_rect(
        center=(int(windowWidth / 5) + int(windowWidth / 512), int(windowHeight / 2) + int(windowWidth / 512)))
    screen.blit(threnorSide, threnorSide_tb)
    threnorSide = text(windowWidth / 25).render('Threnor Alliance', False, 'White')
    threnorSide_tb = threnorSide.get_rect(center=(int(windowWidth / 5), int(windowHeight / 2)))
    screen.blit(threnorSide, threnorSide_tb)
    if threnorSide_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', threnorSide_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=int(windowWidth / 425))
        threnorSide = text(windowWidth / 25).render('Threnor Alliance', False, 'White')
        threnorSide_tb = threnorSide.get_rect(center=(int(windowWidth / 5), int(windowHeight / 2)))
        screen.blit(threnorSide, threnorSide_tb)
        if pygame.mouse.get_pressed()[0]:
            pygame.mixer.Sound.play(select_sound)
            selectedArmyInspect = 0
            selectedUnitInspect = 9 * selectedArmyInspect
            gameState = 3
            fade(screen, 'Images/ThrenorBackground.png')
            return
    chaosSide = text(windowWidth / 25).render('Legions of Chaos', False, 'Black')
    chaosSide_tb = chaosSide.get_rect(center=(
        windowWidth - int(windowWidth / 5) + int(windowWidth / 512), int(windowHeight / 2) + int(windowWidth / 512)))
    screen.blit(chaosSide, chaosSide_tb)
    chaosSide = text(windowWidth / 25).render('Legions of Chaos', False, 'White')
    chaosSide_tb = chaosSide.get_rect(center=(windowWidth - int(windowWidth / 5), int(windowHeight / 2)))
    screen.blit(chaosSide, chaosSide_tb)
    if chaosSide_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', chaosSide_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=int(windowWidth / 425))
        chaosSide = text(windowWidth / 25).render('Legions of Chaos', False, 'White')
        chaosSide_tb = chaosSide.get_rect(center=(windowWidth - int(windowWidth / 5), int(windowHeight / 2)))
        screen.blit(chaosSide, chaosSide_tb)
        if pygame.mouse.get_pressed()[0]:
            pygame.mixer.Sound.play(select_sound)
            selectedArmyInspect = 3
            selectedUnitInspect = 9 * selectedArmyInspect
            gameState = 4
            fade(screen, 'Images/ChaosBackground.png')
            return
    showMenuButton()


def threnorUnits():
    global selectedArmyInspect
    global selectedUnitInspect
    offset = windowWidth / 8
    ThrenorBack = pygame.image.load('Images/ThrenorBackground.png').convert()
    ThrenorBack = pygame.transform.scale(ThrenorBack, (windowWidth, windowHeight))
    screen.blit(ThrenorBack, (0, 0))
    iconBack = pygame.image.load('Images/IconBacking.png').convert_alpha()
    iconBack = pygame.transform.scale_by(iconBack, windowWidth / 10000)
    iconBackInverted = pygame.image.load('Images/IconBacking-Inverted.png').convert_alpha()
    iconBackInverted = pygame.transform.scale_by(iconBackInverted, windowWidth / 10000)
    # humans
    army1 = text(windowWidth / 40).render('Humans', False, 'White')
    army1_tb = army1.get_rect(
        center=(int(windowWidth / 2 - offset), int(windowHeight / 8)))
    screen.blit(army1, army1_tb)
    if selectedArmyInspect == 0:
        pygame.draw.rect(screen, 'Black', army1_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=int(windowWidth / 425))
        army1 = text(windowWidth / 40).render('Humans', False, 'White')
        army1_tb = army1.get_rect(
            center=(int(windowWidth / 2 - offset), int(windowHeight / 8)))
        screen.blit(army1, army1_tb)
        showClassGuide(army.armies["Humans"].color)
        showUnitStats(selectedUnitInspect, army.armies["Humans"].color)
    elif army1_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
        pygame.mixer.Sound.play(select_sound)
        selectedArmyInspect = 0
        selectedUnitInspect = 9 * selectedArmyInspect
    # elves
    army2 = text(windowWidth / 40).render('Elves', False, 'White')
    army2_tb = army2.get_rect(
        center=(int(windowWidth / 2), int(windowHeight / 8)))
    screen.blit(army2, army2_tb)
    if selectedArmyInspect == 1:
        pygame.draw.rect(screen, 'Black', army2_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=int(windowWidth / 425))
        army2 = text(windowWidth / 40).render('Elves', False, 'White')
        army2_tb = army2.get_rect(
            center=(int(windowWidth / 2), int(windowHeight / 8)))
        screen.blit(army2, army2_tb)
        showClassGuide(army.armies["Elves"].color)
        showUnitStats(selectedUnitInspect, army.armies["Elves"].color)
    elif army2_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
        pygame.mixer.Sound.play(select_sound)
        selectedArmyInspect = 1
        selectedUnitInspect = 9 * selectedArmyInspect
    # dwarves
    army3 = text(windowWidth / 40).render('Dwarves', False, 'White')
    army3_tb = army3.get_rect(
        center=(int(windowWidth / 2 + offset), int(windowHeight / 8)))
    screen.blit(army3, army3_tb)
    if selectedArmyInspect == 2:
        pygame.draw.rect(screen, 'Black', army3_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=int(windowWidth / 425))
        army3 = text(windowWidth / 40).render('Dwarves', False, 'White')
        army3_tb = army3.get_rect(
            center=(int(windowWidth / 2 + offset), int(windowHeight / 8)))
        screen.blit(army3, army3_tb)
        showClassGuide(army.armies["Dwarves"].color)
        showUnitStats(selectedUnitInspect, army.armies["Dwarves"].color)
    elif army3_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
        pygame.mixer.Sound.play(select_sound)
        selectedArmyInspect = 2
        selectedUnitInspect = 9 * selectedArmyInspect
    unitGrid = []
    back1 = iconBack.get_rect(center=(int(windowWidth / 2) - offset, int(windowHeight / 2) - offset))
    unitGrid.append(back1)
    back2 = iconBack.get_rect(center=(int(windowWidth / 2), int(windowHeight / 2) - offset))
    unitGrid.append(back2)
    back3 = iconBack.get_rect(center=(int(windowWidth / 2) + offset, int(windowHeight / 2) - offset))
    unitGrid.append(back3)
    back4 = iconBack.get_rect(center=(int(windowWidth / 2) - offset, int(windowHeight / 2)))
    unitGrid.append(back4)
    back5 = iconBack.get_rect(center=(int(windowWidth / 2), int(windowHeight / 2)))
    unitGrid.append(back5)
    back6 = iconBack.get_rect(center=(int(windowWidth / 2) + offset, int(windowHeight / 2)))
    unitGrid.append(back6)
    back7 = iconBack.get_rect(center=(int(windowWidth / 2) - offset, int(windowHeight / 2) + offset))
    unitGrid.append(back7)
    back8 = iconBack.get_rect(center=(int(windowWidth / 2), int(windowHeight / 2) + offset))
    unitGrid.append(back8)
    back9 = iconBack.get_rect(center=(int(windowWidth / 2) + offset, int(windowHeight / 2) + offset))
    unitGrid.append(back9)
    for i, spot in enumerate(unitGrid):
        if selectedUnitInspect == (i + 9 * selectedArmyInspect):
            screen.blit(iconBackInverted, spot)
        else:
            screen.blit(iconBack, spot)
        uSprite = units[(i + 9 * selectedArmyInspect)].unitSprite.getSpriteAt(0, currentStep, s=(windowWidth / 340))
        screen.blit(uSprite, spot.move(int(windowWidth / 51.2), int(windowWidth / -265)))
        if (selectedUnitInspect != i + 9 * selectedArmyInspect) and (
                spot.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]):
            selectedUnitInspect = i + 9 * selectedArmyInspect
            pygame.mixer.Sound.play(select_sound)
    showMenuButton()
    showBackButton(2, 'Images/SideSplit.png')


def chaosUnits():
    global selectedArmyInspect
    global selectedUnitInspect
    offset = windowWidth / 8
    ChaosBack = pygame.image.load('Images/ChaosBackground.png').convert()
    ChaosBack = pygame.transform.scale(ChaosBack, (windowWidth, windowHeight))
    screen.blit(ChaosBack, (0, 0))
    iconBack = pygame.image.load('Images/IconBacking.png').convert_alpha()
    iconBack = pygame.transform.scale_by(iconBack, windowWidth / 10000)
    iconBackInverted = pygame.image.load('Images/IconBacking-Inverted.png').convert_alpha()
    iconBackInverted = pygame.transform.scale_by(iconBackInverted, windowWidth / 10000)
    # orcs
    army1 = text(windowWidth / 40).render('Orcs', False, 'White')
    army1_tb = army1.get_rect(
        center=(int(windowWidth / 2 - offset), int(windowHeight / 8)))
    screen.blit(army1, army1_tb)
    if selectedArmyInspect == 3:
        pygame.draw.rect(screen, 'Black', army1_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=int(windowWidth / 425))
        army1 = text(windowWidth / 40).render('Orcs', False, 'White')
        army1_tb = army1.get_rect(
            center=(int(windowWidth / 2 - offset), int(windowHeight / 8)))
        screen.blit(army1, army1_tb)
        showClassGuide(army.armies["Orcs"].color)
        showUnitStats(selectedUnitInspect, army.armies["Orcs"].color)
    elif army1_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
        pygame.mixer.Sound.play(select_sound)
        selectedArmyInspect = 3
        selectedUnitInspect = 9 * selectedArmyInspect
    # beasts
    army2 = text(windowWidth / 40).render('Beasts', False, 'White')
    army2_tb = army2.get_rect(
        center=(int(windowWidth / 2), int(windowHeight / 8)))
    screen.blit(army2, army2_tb)
    if selectedArmyInspect == 4:
        pygame.draw.rect(screen, 'Black', army2_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=int(windowWidth / 425))
        army2 = text(windowWidth / 40).render('Beasts', False, 'White')
        army2_tb = army2.get_rect(
            center=(int(windowWidth / 2), int(windowHeight / 8)))
        screen.blit(army2, army2_tb)
        showClassGuide(army.armies["Beasts"].color)
        showUnitStats(selectedUnitInspect, army.armies["Beasts"].color)
    elif army2_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
        pygame.mixer.Sound.play(select_sound)
        selectedArmyInspect = 4
        selectedUnitInspect = 9 * selectedArmyInspect
    # monsters
    army3 = text(windowWidth / 40).render('Monsters', False, 'White')
    army3_tb = army3.get_rect(
        center=(int(windowWidth / 2 + offset), int(windowHeight / 8)))
    screen.blit(army3, army3_tb)
    if selectedArmyInspect == 5:
        pygame.draw.rect(screen, 'Black', army3_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=int(windowWidth / 425))
        army3 = text(windowWidth / 40).render('Monsters', False, 'White')
        army3_tb = army3.get_rect(
            center=(int(windowWidth / 2 + offset), int(windowHeight / 8)))
        screen.blit(army3, army3_tb)
        showClassGuide(army.armies["Monsters"].color)
        showUnitStats(selectedUnitInspect, army.armies["Monsters"].color)
    elif army3_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
        pygame.mixer.Sound.play(select_sound)
        selectedArmyInspect = 5
        selectedUnitInspect = 9 * selectedArmyInspect
    unitGrid = []
    back1 = iconBack.get_rect(center=(int(windowWidth / 2) - offset, int(windowHeight / 2) - offset))
    unitGrid.append(back1)
    back2 = iconBack.get_rect(center=(int(windowWidth / 2), int(windowHeight / 2) - offset))
    unitGrid.append(back2)
    back3 = iconBack.get_rect(center=(int(windowWidth / 2) + offset, int(windowHeight / 2) - offset))
    unitGrid.append(back3)
    back4 = iconBack.get_rect(center=(int(windowWidth / 2) - offset, int(windowHeight / 2)))
    unitGrid.append(back4)
    back5 = iconBack.get_rect(center=(int(windowWidth / 2), int(windowHeight / 2)))
    unitGrid.append(back5)
    back6 = iconBack.get_rect(center=(int(windowWidth / 2) + offset, int(windowHeight / 2)))
    unitGrid.append(back6)
    back7 = iconBack.get_rect(center=(int(windowWidth / 2) - offset, int(windowHeight / 2) + offset))
    unitGrid.append(back7)
    back8 = iconBack.get_rect(center=(int(windowWidth / 2), int(windowHeight / 2) + offset))
    unitGrid.append(back8)
    back9 = iconBack.get_rect(center=(int(windowWidth / 2) + offset, int(windowHeight / 2) + offset))
    unitGrid.append(back9)
    for i, spot in enumerate(unitGrid):
        if selectedUnitInspect == (i + 9 * selectedArmyInspect):
            screen.blit(iconBackInverted, spot)
        else:
            screen.blit(iconBack, spot)
        uSprite = units[(i + 9 * selectedArmyInspect)].unitSprite.getSpriteAt(0, currentStep, s=(windowWidth / 340))
        screen.blit(uSprite, spot.move(int(windowWidth / 51.2), int(windowWidth / -265)))
        if (selectedUnitInspect != i + 9 * selectedArmyInspect) and (
                spot.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]):
            selectedUnitInspect = i + 9 * selectedArmyInspect
            pygame.mixer.Sound.play(select_sound)
    showMenuButton()
    showBackButton(2, 'Images/SideSplit.png')


def showUnitStats(unitID, color):
    unitName = text(windowWidth / 35).render(units[unitID].name, False, 'White')
    unitName_tb = unitName.get_rect(center=(int(windowWidth / 6), int(windowHeight / 6)))
    pygame.draw.rect(screen, color, unitName_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitName, unitName_tb)
    unitType = text(windowWidth / 40).render(units[unitID].tag, False, 'White')
    unitType_tb = unitType.get_rect(center=(int(windowWidth / 6), int(windowHeight / 6) + int(windowWidth / 35)))
    pygame.draw.rect(screen, color, unitType_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitType, unitType_tb)
    unitStats = text(windowWidth / 50).render('Health: ' + str(units[unitID].stats['health']), False, 'White')
    unitStats_tb = unitStats.get_rect(center=(int(windowWidth / 6), int(windowHeight / 3.3)))
    pygame.draw.rect(screen, color, unitStats_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitStats, unitStats_tb)
    unitStats = text(windowWidth / 50).render('Dodge: ' + str(units[unitID].stats['dodge']), False, 'White')
    unitStats_tb = unitStats.get_rect(center=(int(windowWidth / 6), int(windowHeight / 3.3) + int(windowWidth / 40)))
    pygame.draw.rect(screen, color, unitStats_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitStats, unitStats_tb)
    unitStats = text(windowWidth / 50).render('Physical Defense: ' + str(units[unitID].stats['physicalDefense']), False,
                                              'White')
    unitStats_tb = unitStats.get_rect(
        center=(int(windowWidth / 6), int(windowHeight / 3.3) + int(windowWidth / 40) * 2))
    pygame.draw.rect(screen, color, unitStats_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitStats, unitStats_tb)
    unitStats = text(windowWidth / 50).render('Arcane Defense: ' + str(units[unitID].stats['arcaneDefense']), False,
                                              'White')
    unitStats_tb = unitStats.get_rect(
        center=(int(windowWidth / 6), int(windowHeight / 3.3) + int(windowWidth / 40) * 3))
    pygame.draw.rect(screen, color, unitStats_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitStats, unitStats_tb)
    unitStats = text(windowWidth / 50).render('Movement: ' + str(units[unitID].stats['movement']), False, 'White')
    unitStats_tb = unitStats.get_rect(
        center=(int(windowWidth / 6), int(windowHeight / 3.3) + int(windowWidth / 40) * 4))
    pygame.draw.rect(screen, color, unitStats_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitStats, unitStats_tb)
    unitStats = text(windowWidth / 50).render('Initiative: ' + str(units[unitID].stats['initiative']), False, 'White')
    unitStats_tb = unitStats.get_rect(
        center=(int(windowWidth / 6), int(windowHeight / 3.3) + int(windowWidth / 40) * 5))
    pygame.draw.rect(screen, color, unitStats_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitStats, unitStats_tb)
    unitAttack = text(windowWidth / 50).render(str(units[unitID].attackAction.name), False, 'White')
    unitAttack_tb = unitAttack.get_rect(
        center=(int(windowWidth / 6) - int(windowWidth / 13), int(windowHeight / (5 / 3))))
    pygame.draw.rect(screen, color, unitAttack_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitAttack, unitAttack_tb)
    unitAttack = text(windowWidth / 50).render('Damage: ' + str(units[unitID].attackAction.damage), False, 'White')
    unitAttack_tb = unitAttack.get_rect(
        center=(int(windowWidth / 6) - int(windowWidth / 13), int(windowHeight / (3 / 2))))
    pygame.draw.rect(screen, color, unitAttack_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitAttack, unitAttack_tb)
    unitAttack = text(windowWidth / 50).render('Accuracy: ' + str(units[unitID].attackAction.accuracy), False, 'White')
    unitAttack_tb = unitAttack.get_rect(
        center=(int(windowWidth / 6) - int(windowWidth / 13), int(windowHeight / (3 / 2)) + int(windowWidth / 40)))
    pygame.draw.rect(screen, color, unitAttack_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitAttack, unitAttack_tb)
    unitAttack = text(windowWidth / 50).render('Range: ' + str(units[unitID].attackAction.range), False, 'White')
    unitAttack_tb = unitAttack.get_rect(
        center=(int(windowWidth / 6) - int(windowWidth / 13), int(windowHeight / (3 / 2)) + int(windowWidth / 40) * 2))
    pygame.draw.rect(screen, color, unitAttack_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitAttack, unitAttack_tb)
    unitAttack = text(windowWidth / 50).render('Area: ' + str(units[unitID].attackAction.area), False, 'White')
    unitAttack_tb = unitAttack.get_rect(
        center=(int(windowWidth / 6) - int(windowWidth / 13), int(windowHeight / (3 / 2)) + int(windowWidth / 40) * 3))
    pygame.draw.rect(screen, color, unitAttack_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitAttack, unitAttack_tb)
    unitAbility = text(windowWidth / 50).render(str(units[unitID].abilityAction.name), False, 'White')
    unitAbility_tb = unitAbility.get_rect(
        center=(int(windowWidth / 6) + int(windowWidth / 13), int(windowHeight / (5 / 3))))
    pygame.draw.rect(screen, color, unitAbility_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitAbility, unitAbility_tb)
    unitAbility = text(windowWidth / 50).render('Damage: ' + str(units[unitID].abilityAction.damage), False, 'White')
    unitAbility_tb = unitAbility.get_rect(
        center=(int(windowWidth / 6) + int(windowWidth / 13), int(windowHeight / (3 / 2))))
    pygame.draw.rect(screen, color, unitAbility_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitAbility, unitAbility_tb)
    unitAbility = text(windowWidth / 50).render('Accuracy: ' + str(units[unitID].abilityAction.accuracy), False,
                                                'White')
    unitAbility_tb = unitAbility.get_rect(
        center=(int(windowWidth / 6) + int(windowWidth / 13), int(windowHeight / (3 / 2)) + int(windowWidth / 40)))
    pygame.draw.rect(screen, color, unitAbility_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitAbility, unitAbility_tb)
    unitAbility = text(windowWidth / 50).render('Range: ' + str(units[unitID].abilityAction.range), False, 'White')
    unitAbility_tb = unitAbility.get_rect(
        center=(int(windowWidth / 6) + int(windowWidth / 13), int(windowHeight / (3 / 2)) + int(windowWidth / 40) * 2))
    pygame.draw.rect(screen, color, unitAbility_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitAbility, unitAbility_tb)
    unitAbility = text(windowWidth / 50).render('Area: ' + str(units[unitID].abilityAction.area), False, 'White')
    unitAbility_tb = unitAbility.get_rect(
        center=(int(windowWidth / 6) + int(windowWidth / 13), int(windowHeight / (3 / 2)) + int(windowWidth / 40) * 3))
    pygame.draw.rect(screen, color, unitAbility_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 425))
    screen.blit(unitAbility, unitAbility_tb)


def showClassGuide(color):
    classGuideText = pygame.image.load('Images/ClassesText.png').convert_alpha()
    classGuideText = pygame.transform.scale_by(classGuideText, windowWidth / 2250)
    classGuide = classGuideText.get_rect(center=(int(windowWidth / (6 / 5)), int(windowHeight / 2)))
    pygame.draw.rect(screen, color, classGuide.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 100))
    screen.blit(classGuideText, classGuide)


def playerJoin():
    global players
    playMusic("Kingdom-Come-Draconis.mp3")
    playerJoinScreen = pygame.image.load('Images/playerJoin.png').convert()
    playerJoinScreen = pygame.transform.scale(playerJoinScreen, (windowWidth, windowHeight))
    screen.blit(playerJoinScreen, (0, 0))
    # ------------------------------------------------------------------------------------------
    player1 = text(windowWidth / 25).render('Player 1', False, 'Black')
    player1_tb = player1.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 512), int(windowHeight / 8) + int(windowWidth / 512)))
    screen.blit(player1, player1_tb)
    if players["Player1"].controller == 2:
        player1 = text(windowWidth / 25).render('Player 1', False, army.armies["None"].color)
    else:
        player1 = text(windowWidth / 25).render('Player 1', False, 'White')
    player1_tb = player1.get_rect(center=(int(windowWidth / 4), int(windowHeight / 8)))
    screen.blit(player1, player1_tb)
    if players["Player1"].ready:
        playerReady = text(windowWidth / 50).render('Confirm', False, 'White')
    else:
        playerReady = text(windowWidth / 50).render('Confirm', False, army.armies["None"].color)
    playerReady_tb = playerReady.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 6), int(windowHeight / 8) + int(windowWidth / 512)))
    pygame.draw.rect(screen, 'Black', playerReady_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(playerReady, playerReady_tb)
    if (playerReady_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and
            not players["Player1"].ready):
        pygame.mixer.Sound.play(select_sound)
        players["Player1"].ready = True
    if players["Player1"].controller == 0:
        p1p = text(windowWidth / 40).render('Player', False, 'White')
    else:
        p1p = text(windowWidth / 40).render('Player', False, army.armies["None"].color)
    p1p_tb = p1p.get_rect(center=(int(windowWidth / 4) - int(windowWidth / 14) + int(windowWidth / 128),
                                  int(windowHeight / 8) + int(windowHeight / 12)))
    pygame.draw.rect(screen, 'Black', p1p_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1p, p1p_tb)
    if p1p_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and players[
            "Player1"].controller != 0:
        pygame.mixer.Sound.play(select_sound)
        players["Player1"].controller = 0
        players["Player1"].ready = False
    if players["Player1"].controller == 1:
        p1a = text(windowWidth / 40).render('AI', False, 'White')
    else:
        p1a = text(windowWidth / 40).render('AI', False, army.armies["None"].color)
    p1a_tb = p1a.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 128), int(windowHeight / 8) + int(windowHeight / 12)))
    pygame.draw.rect(screen, 'Black', p1a_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1a, p1a_tb)
    if (p1a_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and
            players["Player1"].controller != 1):
        pygame.mixer.Sound.play(select_sound)
        players["Player1"].controller = 1
        players["Player1"].ready = True
    if players["Player1"].controller == 2:
        p1n = text(windowWidth / 40).render('None', False, 'White')
    else:
        p1n = text(windowWidth / 40).render('None', False, army.armies["None"].color)
    p1n_tb = p1n.get_rect(center=(int(windowWidth / 4) + int(windowWidth / 17) + int(windowWidth / 128),
                                  int(windowHeight / 8) + int(windowHeight / 12)))
    pygame.draw.rect(screen, 'Black', p1n_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1n, p1n_tb)
    if p1n_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and players[
            "Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player1"].controller = 2
        players["Player1"].ready = True
    if players["Player1"].faction == army.armies["Humans"] and players["Player1"].controller != 2:
        p1human = text(windowWidth / 40).render('Humans', False, 'White')
    else:
        p1human = text(windowWidth / 40).render('Humans', False, army.armies["None"].color)
    p1human_tb = p1human.get_rect(
        center=(int(windowWidth / 4) - int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 8))
    pygame.draw.rect(screen, army.armies["Humans"].color,
                     p1human_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1human, p1human_tb)
    if p1human_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Humans"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player1"].faction = army.armies["Humans"]
    if players["Player1"].faction == army.armies["Elves"] and players["Player1"].controller != 2:
        p1elves = text(windowWidth / 40).render('Elves', False, 'White')
    else:
        p1elves = text(windowWidth / 40).render('Elves', False, army.armies["None"].color)
    p1elves_tb = p1elves.get_rect(
        center=(int(windowWidth / 4) - int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 11))
    pygame.draw.rect(screen, army.armies["Elves"].color,
                     p1elves_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1elves, p1elves_tb)
    if p1elves_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Elves"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player1"].faction = army.armies["Elves"]
    if players["Player1"].faction == army.armies["Dwarves"] and players["Player1"].controller != 2:
        p1dwarves = text(windowWidth / 40).render('Dwarves', False, 'White')
    else:
        p1dwarves = text(windowWidth / 40).render('Dwarves', False, army.armies["None"].color)
    p1dwarves_tb = p1dwarves.get_rect(
        center=(int(windowWidth / 4) - int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 14))
    pygame.draw.rect(screen, army.armies["Dwarves"].color,
                     p1dwarves_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1dwarves, p1dwarves_tb)
    if p1dwarves_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Dwarves"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player1"].faction = army.armies["Dwarves"]
    if players["Player1"].faction == army.armies["Orcs"] and players["Player1"].controller != 2:
        p1orcs = text(windowWidth / 40).render('Orcs', False, 'White')
    else:
        p1orcs = text(windowWidth / 40).render('Orcs', False, army.armies["None"].color)
    p1orcs_tb = p1orcs.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 8))
    pygame.draw.rect(screen, army.armies["Orcs"].color,
                     p1orcs_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1orcs, p1orcs_tb)
    if p1orcs_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Orcs"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player1"].faction = army.armies["Orcs"]
    if players["Player1"].faction == army.armies["Beasts"] and players["Player1"].controller != 2:
        p1beasts = text(windowWidth / 40).render('Beasts', False, 'White')
    else:
        p1beasts = text(windowWidth / 40).render('Beasts', False, army.armies["None"].color)
    p1beasts_tb = p1beasts.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 11))
    pygame.draw.rect(screen, army.armies["Beasts"].color,
                     p1beasts_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1beasts, p1beasts_tb)
    if p1beasts_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Beasts"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player1"].faction = army.armies["Beasts"]
    if players["Player1"].faction == army.armies["Monsters"] and players["Player1"].controller != 2:
        p1monsters = text(windowWidth / 40).render('Monsters', False, 'White')
    else:
        p1monsters = text(windowWidth / 40).render('Monsters', False, army.armies["None"].color)
    p1monsters_tb = p1monsters.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 14))
    pygame.draw.rect(screen, army.armies["Monsters"].color,
                     p1monsters_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1monsters, p1monsters_tb)
    if p1monsters_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Monsters"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player1"].faction = army.armies["Monsters"]
    # ------------------------------------------------------------------------------------------
    player2 = text(windowWidth / 25).render('Player 2', False, 'Black')
    player2_tb = player2.get_rect(
        center=(int(windowWidth / (4 / 3)) + int(windowWidth / 512), int(windowHeight / 8) + int(windowWidth / 512)))
    screen.blit(player2, player2_tb)
    if players["Player2"].controller == 2:
        player2 = text(windowWidth / 25).render('Player 2', False, army.armies["None"].color)
    else:
        player2 = text(windowWidth / 25).render('Player 2', False, 'White')
    player2_tb = player2.get_rect(center=(int(windowWidth / (4 / 3)), int(windowHeight / 8)))
    screen.blit(player2, player2_tb)
    if players["Player2"].ready:
        playerReady = text(windowWidth / 50).render('Confirm', False, 'White')
    else:
        playerReady = text(windowWidth / 50).render('Confirm', False, army.armies["None"].color)
    playerReady_tb = playerReady.get_rect(
        center=(int(windowWidth / (4 / 3)) - int(windowWidth / 6), int(windowHeight / 8) + int(windowWidth / 512)))
    pygame.draw.rect(screen, 'Black', playerReady_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(playerReady, playerReady_tb)
    if playerReady_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and not players[
            "Player2"].ready:
        pygame.mixer.Sound.play(select_sound)
        players["Player2"].ready = True
    if players["Player2"].controller == 0:
        p1p = text(windowWidth / 40).render('Player', False, 'White')
    else:
        p1p = text(windowWidth / 40).render('Player', False, army.armies["None"].color)
    p1p_tb = p1p.get_rect(center=(int(windowWidth / (4 / 3)) - int(windowWidth / 14) + int(windowWidth / 128),
                                  int(windowHeight / 8) + int(windowHeight / 12)))
    pygame.draw.rect(screen, 'Black', p1p_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1p, p1p_tb)
    if p1p_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and players[
            "Player2"].controller != 0:
        pygame.mixer.Sound.play(select_sound)
        players["Player2"].controller = 0
        players["Player2"].ready = False
    if players["Player2"].controller == 1:
        p1a = text(windowWidth / 40).render('AI', False, 'White')
    else:
        p1a = text(windowWidth / 40).render('AI', False, army.armies["None"].color)
    p1a_tb = p1a.get_rect(
        center=(int(windowWidth / (4 / 3)) + int(windowWidth / 128), int(windowHeight / 8) + int(windowHeight / 12)))
    pygame.draw.rect(screen, 'Black', p1a_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1a, p1a_tb)
    if p1a_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and players[
            "Player2"].controller != 1:
        pygame.mixer.Sound.play(select_sound)
        players["Player2"].controller = 1
        players["Player2"].ready = True
    if players["Player2"].controller == 2:
        p1n = text(windowWidth / 40).render('None', False, 'White')
    else:
        p1n = text(windowWidth / 40).render('None', False, army.armies["None"].color)
    p1n_tb = p1n.get_rect(center=(int(windowWidth / (4 / 3)) + int(windowWidth / 17) + int(windowWidth / 128),
                                  int(windowHeight / 8) + int(windowHeight / 12)))
    pygame.draw.rect(screen, 'Black', p1n_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1n, p1n_tb)
    if p1n_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and players[
            "Player2"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player2"].controller = 2
        players["Player2"].ready = True
    if players["Player2"].faction == army.armies["Humans"] and players["Player2"].controller != 2:
        p1human = text(windowWidth / 40).render('Humans', False, 'White')
    else:
        p1human = text(windowWidth / 40).render('Humans', False, army.armies["None"].color)
    p1human_tb = p1human.get_rect(
        center=(int(windowWidth / (4 / 3)) - int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 8))
    pygame.draw.rect(screen, army.armies["Humans"].color,
                     p1human_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1human, p1human_tb)
    if p1human_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Humans"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player2"].faction = army.armies["Humans"]
    if players["Player2"].faction == army.armies["Elves"] and players["Player2"].controller != 2:
        p1elves = text(windowWidth / 40).render('Elves', False, 'White')
    else:
        p1elves = text(windowWidth / 40).render('Elves', False, army.armies["None"].color)
    p1elves_tb = p1elves.get_rect(center=(
        int(windowWidth / (4 / 3)) - int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 11))
    pygame.draw.rect(screen, army.armies["Elves"].color,
                     p1elves_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1elves, p1elves_tb)
    if p1elves_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Elves"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player2"].faction = army.armies["Elves"]
    if players["Player2"].faction == army.armies["Dwarves"] and players["Player2"].controller != 2:
        p1dwarves = text(windowWidth / 40).render('Dwarves', False, 'White')
    else:
        p1dwarves = text(windowWidth / 40).render('Dwarves', False, army.armies["None"].color)
    p1dwarves_tb = p1dwarves.get_rect(center=(
        int(windowWidth / (4 / 3)) - int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 14))
    pygame.draw.rect(screen, army.armies["Dwarves"].color,
                     p1dwarves_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1dwarves, p1dwarves_tb)
    if p1dwarves_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Dwarves"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player2"].faction = army.armies["Dwarves"]
    if players["Player2"].faction == army.armies["Orcs"] and players["Player2"].controller != 2:
        p1orcs = text(windowWidth / 40).render('Orcs', False, 'White')
    else:
        p1orcs = text(windowWidth / 40).render('Orcs', False, army.armies["None"].color)
    p1orcs_tb = p1orcs.get_rect(
        center=(int(windowWidth / (4 / 3)) + int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 8))
    pygame.draw.rect(screen, army.armies["Orcs"].color,
                     p1orcs_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1orcs, p1orcs_tb)
    if p1orcs_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Orcs"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player2"].faction = army.armies["Orcs"]
    if players["Player2"].faction == army.armies["Beasts"] and players["Player2"].controller != 2:
        p1beasts = text(windowWidth / 40).render('Beasts', False, 'White')
    else:
        p1beasts = text(windowWidth / 40).render('Beasts', False, army.armies["None"].color)
    p1beasts_tb = p1beasts.get_rect(center=(
        int(windowWidth / (4 / 3)) + int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 11))
    pygame.draw.rect(screen, army.armies["Beasts"].color,
                     p1beasts_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1beasts, p1beasts_tb)
    if p1beasts_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Beasts"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player2"].faction = army.armies["Beasts"]
    if players["Player2"].faction == army.armies["Monsters"] and players["Player2"].controller != 2:
        p1monsters = text(windowWidth / 40).render('Monsters', False, 'White')
    else:
        p1monsters = text(windowWidth / 40).render('Monsters', False, army.armies["None"].color)
    p1monsters_tb = p1monsters.get_rect(center=(
        int(windowWidth / (4 / 3)) + int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 14))
    pygame.draw.rect(screen, army.armies["Monsters"].color,
                     p1monsters_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1monsters, p1monsters_tb)
    if p1monsters_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Monsters"]) and players["Player2"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player2"].faction = army.armies["Monsters"]
    # ------------------------------------------------------------------------------------------
    player3 = text(windowWidth / 25).render('Player 3', False, 'Black')
    player3_tb = player3.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 512), int(windowHeight / 2) + int(windowWidth / 512)))
    screen.blit(player3, player3_tb)
    if players["Player3"].controller == 2:
        player3 = text(windowWidth / 25).render('Player 3', False, army.armies["None"].color)
    else:
        player3 = text(windowWidth / 25).render('Player 3', False, 'White')
    player3_tb = player3.get_rect(center=(int(windowWidth / 4), int(windowHeight / 2)))
    screen.blit(player3, player3_tb)
    if players["Player3"].ready:
        playerReady = text(windowWidth / 50).render('Confirm', False, 'White')
    else:
        playerReady = text(windowWidth / 50).render('Confirm', False, army.armies["None"].color)
    playerReady_tb = playerReady.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 6), int(windowHeight / 2) + int(windowWidth / 512)))
    pygame.draw.rect(screen, 'Black', playerReady_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(playerReady, playerReady_tb)
    if playerReady_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and not players[
            "Player3"].ready:
        pygame.mixer.Sound.play(select_sound)
        players["Player3"].ready = True
    if players["Player3"].controller == 0:
        p1p = text(windowWidth / 40).render('Player', False, 'White')
    else:
        p1p = text(windowWidth / 40).render('Player', False, army.armies["None"].color)
    p1p_tb = p1p.get_rect(center=(int(windowWidth / 4) - int(windowWidth / 14) + int(windowWidth / 128),
                                  int(windowHeight / 2) + int(windowHeight / 12)))
    pygame.draw.rect(screen, 'Black', p1p_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1p, p1p_tb)
    if p1p_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and players[
            "Player3"].controller != 0:
        pygame.mixer.Sound.play(select_sound)
        players["Player3"].controller = 0
        players["Player3"].ready = False
    if players["Player3"].controller == 1:
        p1a = text(windowWidth / 40).render('AI', False, 'White')
    else:
        p1a = text(windowWidth / 40).render('AI', False, army.armies["None"].color)
    p1a_tb = p1a.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 128), int(windowHeight / 2) + int(windowHeight / 12)))
    pygame.draw.rect(screen, 'Black', p1a_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1a, p1a_tb)
    if p1a_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and players[
            "Player3"].controller != 1:
        pygame.mixer.Sound.play(select_sound)
        players["Player3"].controller = 1
        players["Player3"].ready = True
    if players["Player3"].controller == 2:
        p1n = text(windowWidth / 40).render('None', False, 'White')
    else:
        p1n = text(windowWidth / 40).render('None', False, army.armies["None"].color)
    p1n_tb = p1n.get_rect(center=(int(windowWidth / 4) + int(windowWidth / 17) + int(windowWidth / 128),
                                  int(windowHeight / 2) + int(windowHeight / 12)))
    pygame.draw.rect(screen, 'Black', p1n_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1n, p1n_tb)
    if p1n_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and players[
            "Player3"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player3"].controller = 2
        players["Player3"].ready = True
    if players["Player3"].faction == army.armies["Humans"] and players["Player3"].controller != 2:
        p1human = text(windowWidth / 40).render('Humans', False, 'White')
    else:
        p1human = text(windowWidth / 40).render('Humans', False, army.armies["None"].color)
    p1human_tb = p1human.get_rect(
        center=(int(windowWidth / 4) - int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 8))
    pygame.draw.rect(screen, army.armies["Humans"].color,
                     p1human_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1human, p1human_tb)
    if p1human_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Humans"]) and players["Player3"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player3"].faction = army.armies["Humans"]
    if players["Player3"].faction == army.armies["Elves"] and players["Player3"].controller != 2:
        p1elves = text(windowWidth / 40).render('Elves', False, 'White')
    else:
        p1elves = text(windowWidth / 40).render('Elves', False, army.armies["None"].color)
    p1elves_tb = p1elves.get_rect(
        center=(int(windowWidth / 4) - int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 11))
    pygame.draw.rect(screen, army.armies["Elves"].color,
                     p1elves_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1elves, p1elves_tb)
    if p1elves_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Elves"]) and players["Player3"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player3"].faction = army.armies["Elves"]
    if players["Player3"].faction == army.armies["Dwarves"] and players["Player3"].controller != 2:
        p1dwarves = text(windowWidth / 40).render('Dwarves', False, 'White')
    else:
        p1dwarves = text(windowWidth / 40).render('Dwarves', False, army.armies["None"].color)
    p1dwarves_tb = p1dwarves.get_rect(
        center=(int(windowWidth / 4) - int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 14))
    pygame.draw.rect(screen, army.armies["Dwarves"].color,
                     p1dwarves_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1dwarves, p1dwarves_tb)
    if p1dwarves_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Dwarves"]) and players["Player3"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player3"].faction = army.armies["Dwarves"]
    if players["Player3"].faction == army.armies["Orcs"] and players["Player3"].controller != 2:
        p1orcs = text(windowWidth / 40).render('Orcs', False, 'White')
    else:
        p1orcs = text(windowWidth / 40).render('Orcs', False, army.armies["None"].color)
    p1orcs_tb = p1orcs.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 8))
    pygame.draw.rect(screen, army.armies["Orcs"].color,
                     p1orcs_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1orcs, p1orcs_tb)
    if p1orcs_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Orcs"]) and players["Player3"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player3"].faction = army.armies["Orcs"]
    if players["Player3"].faction == army.armies["Beasts"] and players["Player3"].controller != 2:
        p1beasts = text(windowWidth / 40).render('Beasts', False, 'White')
    else:
        p1beasts = text(windowWidth / 40).render('Beasts', False, army.armies["None"].color)
    p1beasts_tb = p1beasts.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 11))
    pygame.draw.rect(screen, army.armies["Beasts"].color,
                     p1beasts_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1beasts, p1beasts_tb)
    if p1beasts_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Beasts"]) and players["Player3"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player3"].faction = army.armies["Beasts"]
    if players["Player3"].faction == army.armies["Monsters"] and players["Player3"].controller != 2:
        p1monsters = text(windowWidth / 40).render('Monsters', False, 'White')
    else:
        p1monsters = text(windowWidth / 40).render('Monsters', False, army.armies["None"].color)
    p1monsters_tb = p1monsters.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 14))
    pygame.draw.rect(screen, army.armies["Monsters"].color,
                     p1monsters_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1monsters, p1monsters_tb)
    if p1monsters_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Monsters"]) and players["Player3"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player3"].faction = army.armies["Monsters"]
    # ------------------------------------------------------------------------------------------
    player4 = text(windowWidth / 25).render('Player 4', False, 'Black')
    player4_tb = player4.get_rect(
        center=(int(windowWidth / (4 / 3)) + int(windowWidth / 512), int(windowHeight / 2) + int(windowWidth / 512)))
    screen.blit(player4, player4_tb)
    if players["Player4"].controller == 2:
        player4 = text(windowWidth / 25).render('Player 4', False, army.armies["None"].color)
    else:
        player4 = text(windowWidth / 25).render('Player 4', False, 'White')
    player4_tb = player4.get_rect(center=(int(windowWidth / (4 / 3)), int(windowHeight / 2)))
    screen.blit(player4, player4_tb)
    if players["Player4"].ready:
        playerReady = text(windowWidth / 50).render('Confirm', False, 'White')
    else:
        playerReady = text(windowWidth / 50).render('Confirm', False, army.armies["None"].color)
    playerReady_tb = playerReady.get_rect(
        center=(int(windowWidth / (4 / 3)) - int(windowWidth / 6), int(windowHeight / 2) + int(windowWidth / 512)))
    pygame.draw.rect(screen, 'Black', playerReady_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(playerReady, playerReady_tb)
    if playerReady_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and not players[
            "Player4"].ready:
        pygame.mixer.Sound.play(select_sound)
        players["Player4"].ready = True
    if players["Player4"].controller == 0:
        p1p = text(windowWidth / 40).render('Player', False, 'White')
    else:
        p1p = text(windowWidth / 40).render('Player', False, army.armies["None"].color)
    p1p_tb = p1p.get_rect(center=(int(windowWidth / (4 / 3)) - int(windowWidth / 14) + int(windowWidth / 128),
                                  int(windowHeight / 2) + int(windowHeight / 12)))
    pygame.draw.rect(screen, 'Black', p1p_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1p, p1p_tb)
    if p1p_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and players[
            "Player4"].controller != 0:
        pygame.mixer.Sound.play(select_sound)
        players["Player4"].controller = 0
        players["Player4"].ready = False
    if players["Player4"].controller == 1:
        p1a = text(windowWidth / 40).render('AI', False, 'White')
    else:
        p1a = text(windowWidth / 40).render('AI', False, army.armies["None"].color)
    p1a_tb = p1a.get_rect(
        center=(int(windowWidth / (4 / 3)) + int(windowWidth / 128), int(windowHeight / 2) + int(windowHeight / 12)))
    pygame.draw.rect(screen, 'Black', p1a_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1a, p1a_tb)
    if p1a_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and players[
            "Player4"].controller != 1:
        pygame.mixer.Sound.play(select_sound)
        players["Player4"].controller = 1
        players["Player4"].ready = True
    if players["Player4"].controller == 2:
        p1n = text(windowWidth / 40).render('None', False, 'White')
    else:
        p1n = text(windowWidth / 40).render('None', False, army.armies["None"].color)
    p1n_tb = p1n.get_rect(center=(int(windowWidth / (4 / 3)) + int(windowWidth / 17) + int(windowWidth / 128),
                                  int(windowHeight / 2) + int(windowHeight / 12)))
    pygame.draw.rect(screen, 'Black', p1n_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1n, p1n_tb)
    if p1n_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and players[
            "Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player4"].controller = 2
        players["Player4"].ready = True
    if players["Player4"].faction == army.armies["Humans"] and players["Player4"].controller != 2:
        p1human = text(windowWidth / 40).render('Humans', False, 'White')
    else:
        p1human = text(windowWidth / 40).render('Humans', False, army.armies["None"].color)
    p1human_tb = p1human.get_rect(
        center=(int(windowWidth / (4 / 3)) - int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 8))
    pygame.draw.rect(screen, army.armies["Humans"].color,
                     p1human_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1human, p1human_tb)
    if p1human_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Humans"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player4"].faction = army.armies["Humans"]
    if players["Player4"].faction == army.armies["Elves"] and players["Player4"].controller != 2:
        p1elves = text(windowWidth / 40).render('Elves', False, 'White')
    else:
        p1elves = text(windowWidth / 40).render('Elves', False, army.armies["None"].color)
    p1elves_tb = p1elves.get_rect(center=(
        int(windowWidth / (4 / 3)) - int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 11))
    pygame.draw.rect(screen, army.armies["Elves"].color,
                     p1elves_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1elves, p1elves_tb)
    if p1elves_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Elves"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player4"].faction = army.armies["Elves"]
    if players["Player4"].faction == army.armies["Dwarves"] and players["Player4"].controller != 2:
        p1dwarves = text(windowWidth / 40).render('Dwarves', False, 'White')
    else:
        p1dwarves = text(windowWidth / 40).render('Dwarves', False, army.armies["None"].color)
    p1dwarves_tb = p1dwarves.get_rect(center=(
        int(windowWidth / (4 / 3)) - int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 14))
    pygame.draw.rect(screen, army.armies["Dwarves"].color,
                     p1dwarves_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1dwarves, p1dwarves_tb)
    if p1dwarves_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Dwarves"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player4"].faction = army.armies["Dwarves"]
    if players["Player4"].faction == army.armies["Orcs"] and players["Player4"].controller != 2:
        p1orcs = text(windowWidth / 40).render('Orcs', False, 'White')
    else:
        p1orcs = text(windowWidth / 40).render('Orcs', False, army.armies["None"].color)
    p1orcs_tb = p1orcs.get_rect(
        center=(int(windowWidth / (4 / 3)) + int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 8))
    pygame.draw.rect(screen, army.armies["Orcs"].color,
                     p1orcs_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1orcs, p1orcs_tb)
    if p1orcs_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Orcs"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player4"].faction = army.armies["Orcs"]
    if players["Player4"].faction == army.armies["Beasts"] and players["Player4"].controller != 2:
        p1beasts = text(windowWidth / 40).render('Beasts', False, 'White')
    else:
        p1beasts = text(windowWidth / 40).render('Beasts', False, army.armies["None"].color)
    p1beasts_tb = p1beasts.get_rect(center=(
        int(windowWidth / (4 / 3)) + int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 11))
    pygame.draw.rect(screen, army.armies["Beasts"].color,
                     p1beasts_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1beasts, p1beasts_tb)
    if p1beasts_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Beasts"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player4"].faction = army.armies["Beasts"]
    if players["Player4"].faction == army.armies["Monsters"] and players["Player4"].controller != 2:
        p1monsters = text(windowWidth / 40).render('Monsters', False, 'White')
    else:
        p1monsters = text(windowWidth / 40).render('Monsters', False, army.armies["None"].color)
    p1monsters_tb = p1monsters.get_rect(center=(
        int(windowWidth / (4 / 3)) + int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 14))
    pygame.draw.rect(screen, army.armies["Monsters"].color,
                     p1monsters_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1monsters, p1monsters_tb)
    if p1monsters_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            army.armies["Monsters"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player4"].faction = army.armies["Monsters"]
    # ------------------------------------------------------------------------------------------
    global gameState
    battleBegin = text(windowWidth / 20).render('TO BATTLE', False, 'Black')
    battleBegin_tb = battleBegin.get_rect(
        center=(int(windowWidth / 2) + int(windowWidth / 256), int(windowHeight / 3) + int(windowWidth / 256)))
    screen.blit(battleBegin, battleBegin_tb)
    if players["Player1"].ready and players["Player2"].ready and players["Player3"].ready and players["Player4"].ready:
        if currentFrame % 30 < 15:
            battleBegin = text(windowWidth / 20).render('TO BATTLE', False, 'White')
            battleBegin_tb = battleBegin.get_rect(center=(int(windowWidth / 2), int(windowHeight / 3)))
            screen.blit(battleBegin, battleBegin_tb)
        else:
            battleBegin = text(windowWidth / 20).render('TO BATTLE', False, army.armies["None"].color)
            battleBegin_tb = battleBegin.get_rect(center=(int(windowWidth / 2), int(windowHeight / 3)))
            screen.blit(battleBegin, battleBegin_tb)
        if battleBegin_tb.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, 'Black', battleBegin_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                             border_radius=int(windowWidth / 425))
            battleBegin = text(windowWidth / 20).render('TO BATTLE', False, 'White')
            battleBegin_tb = battleBegin.get_rect(center=(int(windowWidth / 2), int(windowHeight / 3)))
            screen.blit(battleBegin, battleBegin_tb)
            if pygame.mouse.get_pressed()[0]:
                pygame.mixer.Sound.play(select_sound)
                global gameMap
                gameMap = createMap(units, players["Player1"], players["Player2"], players["Player3"],
                                    players["Player4"])
                gameState = 0
                return
    else:
        battleBegin = text(windowWidth / 20).render('TO BATTLE', False, army.armies["None"].color)
        battleBegin_tb = battleBegin.get_rect(center=(int(windowWidth / 2), int(windowHeight / 3)))
        screen.blit(battleBegin, battleBegin_tb)
    showMenuButton()


def updateTurnState(state):
    # 0 - in menu
    # 1 - movement
    # 2 - attacking
    # 3 - ability
    # 4 - playing animation
    # 5 - end turn
    global turnState
    turnState = state
    screen.blit(renderMap(battleMap, currentStep), (0, cameraCenter))


def showNext(nextTurn):
    nextUnitName_B = text(windowWidth / 40).render('Next: ' + nextTurn.name, False, 'Black')
    nextUnitName_tb_B = nextUnitName_B.get_rect(
        center=(int(windowWidth / 2) + int(windowWidth / 512), int(windowWidth / 64) + int(windowWidth / 512)))
    nextUnitName = text(windowWidth / 40).render('Next: ' + nextTurn.name, False, 'White')
    nextUnitName_tb = nextUnitName.get_rect(center=(int(windowWidth / 2), int(windowWidth / 64)))
    pygame.draw.rect(screen, army.armies[nextTurn.allegiance].color,
                     nextUnitName_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                     border_radius=int(windowWidth / 100))
    screen.blit(nextUnitName_B, nextUnitName_tb_B)
    screen.blit(nextUnitName, nextUnitName_tb)


def showMovement(troop):
    global center
    movementSurface = battleMap.copy()
    movementSurface.fill(Color(0, 0, 0, 0))
    moveOkay = pygame.image.load('Images/moveOkay.png').convert_alpha()
    moveOkay = pygame.transform.scale(moveOkay, (movementSurface.get_width() / 33, movementSurface.get_width() / 33))
    moveBad = pygame.image.load('Images/moveBad.png').convert_alpha()
    moveBad = pygame.transform.scale(moveBad, (movementSurface.get_width() / 33, movementSurface.get_width() / 33))
    moveChoose = pygame.image.load('Images/moveChoose.png').convert_alpha()
    moveChoose = pygame.transform.scale(moveChoose,
                                        (movementSurface.get_width() / 33, movementSurface.get_width() / 33))
    moveCurrent = pygame.image.load('Images/moveCurrent.png').convert_alpha()
    moveCurrent = pygame.transform.scale(moveCurrent,
                                         (movementSurface.get_width() / 33, movementSurface.get_width() / 33))
    spaces = troop.getNextMoves()
    for space in spaces:
        x, y = space
        if spaces[space][0]:
            mouseX, mouseY = pygame.mouse.get_pos()
            mouseY -= cameraCenter
            if movementSurface.get_width() / 33 * (
                    x - 1) <= mouseX <= movementSurface.get_width() / 33 * x and movementSurface.get_width() / 33 * (
                    y - 1) <= mouseY <= movementSurface.get_width() / 33 * y:
                movementSurface.blit(moveChoose, (
                    movementSurface.get_width() / 33 * (x - 1), movementSurface.get_height() / 33 * (y - 1)))
                if abs(troop.currentX - x) > abs(troop.currentY - y):
                    if troop.currentX > x:
                        troop.facing = 1
                    elif troop.currentX < x:
                        troop.facing = 2
                elif abs(troop.currentX - x) < abs(troop.currentY - y):
                    if troop.currentY > y:
                        troop.facing = 3
                    elif troop.currentY < y:
                        troop.facing = 0
                if pygame.mouse.get_pressed()[0]:
                    pygame.mixer.Sound.play(select_sound)
                    updatePosition(troop.currentX, troop.currentY, x, y)
                    troop.moved = True
                    updateTurnState(0)
            else:
                movementSurface.blit(moveOkay, (
                    movementSurface.get_width() / 33 * (x - 1), movementSurface.get_height() / 33 * (y - 1)))
        elif x == troop.currentX and y == troop.currentY:
            movementSurface.blit(moveCurrent, (
                movementSurface.get_width() / 33 * (x - 1), movementSurface.get_height() / 33 * (y - 1)))
        else:
            movementSurface.blit(moveBad, (
                movementSurface.get_width() / 33 * (x - 1), movementSurface.get_height() / 33 * (y - 1)))
    movementSurface.set_alpha(154)
    screen.blit(movementSurface, (0, cameraCenter))


def showAction(troop, act):
    global center
    global actions
    global effects
    actionSurface = battleMap.copy()
    actionSurface.fill(Color(0, 0, 0, 0))
    actionRange = pygame.image.load('Images/moveOkay.png').convert_alpha()
    actionRange = pygame.transform.scale(actionRange, (actionSurface.get_width() / 33, actionSurface.get_width() / 33))
    currentSpot = pygame.image.load('Images/moveCurrent.png').convert_alpha()
    currentSpot = pygame.transform.scale(currentSpot, (actionSurface.get_width() / 33, actionSurface.get_width() / 33))
    actionEffect = pygame.image.load('Images/moveChoose.png').convert_alpha()
    actionEffect = pygame.transform.scale(actionEffect,
                                          (actionSurface.get_width() / 33, actionSurface.get_width() / 33))
    if act.range > 0:
        spaces = action.getArea(troop.currentX, troop.currentY, act.range)
        for space in spaces:
            x, y = space
            if x == troop.currentX and y == troop.currentY:
                actionSurface.blit(currentSpot, (
                    actionSurface.get_width() / 33 * (x - 1), actionSurface.get_height() / 33 * (y - 1)))
            else:
                actionSurface.blit(actionRange, (
                    actionSurface.get_width() / 33 * (x - 1), actionSurface.get_height() / 33 * (y - 1)))
            mouseX, mouseY = pygame.mouse.get_pos()
            mouseY -= cameraCenter
            if actionSurface.get_width() / 33 * (
                    x - 1) <= mouseX <= actionSurface.get_width() / 33 * x and actionSurface.get_width() / 33 * (
                    y - 1) <= mouseY <= actionSurface.get_width() / 33 * y:
                effectSpaces = action.getArea(x, y, act.area - 1)
                if abs(troop.currentX - x) > abs(troop.currentY - y):
                    if troop.currentX > x:
                        troop.facing = 1
                    elif troop.currentX < x:
                        troop.facing = 2
                elif abs(troop.currentX - x) < abs(troop.currentY - y):
                    if troop.currentY > y:
                        troop.facing = 3
                    elif troop.currentY < y:
                        troop.facing = 0
                for effectSpace in effectSpaces:
                    xz, yz = effectSpace
                    actionSurface.blit(actionEffect, (
                        actionSurface.get_width() / 33 * (xz - 1), actionSurface.get_height() / 33 * (yz - 1)))
                if pygame.mouse.get_pressed()[0] and not (actionSurface.get_width() / 33 * (
                        troop.currentX - 1) <= mouseX <= actionSurface.get_width() / 33 * troop.currentX and actionSurface.get_width() / 33 * (
                                                                  troop.currentY - 1) <= mouseY <= actionSurface.get_width() / 33 * troop.currentY):
                    pygame.mixer.Sound.play(select_sound)
                    actions = act
                    effects = effectSpaces
                    updateTurnState(4)
    else:
        actions = act
        effects = {(troop.currentX, troop.currentY)}
        updateTurnState(4)
    actionSurface.set_alpha(154)
    screen.blit(actionSurface, (0, cameraCenter))


def takeTurn(currentTurn):
    global turnState
    global center
    if turnState == 0:
        HP_B = text(windowWidth / 35).render(str(currentTurn.stats['health']) + " HP", False, 'Black')
        HP_tb_B = HP_B.get_rect(
            center=(int(windowWidth / (4 / 3) - windowWidth / 64) + int(windowWidth / 512),
                    int(windowHeight / (12 / 11)) + int(windowWidth / 512)))
        HP = text(windowWidth / 35).render(str(currentTurn.stats['health']) + " HP", False, 'White')
        HP_tb = HP.get_rect(
            center=(int(windowWidth / (4 / 3) - windowWidth / 64), int(windowHeight / (12 / 11))))
        pygame.draw.rect(screen, army.armies[currentTurn.allegiance].color,
                         HP_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=int(windowWidth / 100))
        screen.blit(HP_B, HP_tb_B)
        screen.blit(HP, HP_tb)
        pygame.draw.rect(screen, army.armies[currentTurn.allegiance].color,
                         Rect((int(windowWidth / 3), int(windowHeight / (6 / 5))),
                              (int(windowWidth / 3), int(windowHeight / 6))), border_radius=int(windowWidth / 100))
        unitName_B = text(windowWidth / 30).render(currentTurn.name, False, 'Black')
        unitName_tb_B = unitName_B.get_rect(
            center=(int(windowWidth / 2) + int(windowWidth / 512),
                    int(windowHeight / (4 / 3)) + int(windowWidth / 64) + int(windowWidth / 512)))
        unitName = text(windowWidth / 30).render(currentTurn.name, False, 'White')
        unitName_tb = unitName.get_rect(
            center=(int(windowWidth / 2), int(windowHeight / (4 / 3)) + int(windowWidth / 64)))
        pygame.draw.rect(screen, army.armies[currentTurn.allegiance].color,
                         unitName_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=int(windowWidth / 100))
        screen.blit(unitName_B, unitName_tb_B)
        screen.blit(unitName, unitName_tb)
        fullStats_B = text(windowWidth / 35).render("Stats", False, 'Black')
        fullStats_tb_B = fullStats_B.get_rect(
            center=(int(windowWidth / 4 + windowWidth / 64) + int(windowWidth / 512),
                    int(windowHeight / (12 / 11)) + int(windowWidth / 512)))
        fullStats = text(windowWidth / 35).render("Stats", False, 'White')
        fullStats_tb = fullStats.get_rect(
            center=(int(windowWidth / 4 + windowWidth / 64), int(windowHeight / (12 / 11))))
        if fullStats_tb.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, 'Black', fullStats_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                             border_radius=int(windowWidth / 100))
            if pygame.mouse.get_pressed()[0]:
                showUnitStats(list(units.keys())[list(units.values()).index(currentTurn)],
                              army.armies[currentTurn.allegiance].color)
        else:
            pygame.draw.rect(screen, army.armies[currentTurn.allegiance].color,
                             fullStats_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                             border_radius=int(windowWidth / 100))
        screen.blit(fullStats_B, fullStats_tb_B)
        screen.blit(fullStats, fullStats_tb)
        if currentTurn.moved:
            move = text(windowWidth / 30).render('Move', False, army.armies['None'].color)
        else:
            move = text(windowWidth / 30).render('Move', False, 'White')
        move_tb = move.get_rect(center=(int(windowWidth / 2 - windowWidth / 12), int(windowHeight / (24 / 21))))
        if move_tb.collidepoint(pygame.mouse.get_pos()) and not currentTurn.moved:
            pygame.draw.rect(screen, 'Black', move_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                             border_radius=int(windowWidth / 425))
            if pygame.mouse.get_pressed()[0]:
                pygame.mixer.Sound.play(select_sound)
                updateTurnState(1)
                pygame.mouse.set_pos(windowWidth / 33 * (currentTurn.currentX - 0.5),
                                     windowWidth / 33 * (currentTurn.currentY - 0.5) + cameraCenter)
        screen.blit(move, move_tb)
        if currentTurn.acted:
            attack = text(windowWidth / 35).render(currentTurn.attackAction.name, False, army.armies['None'].color)
        else:
            attack = text(windowWidth / 35).render(currentTurn.attackAction.name, False, 'White')
        attack_tb = attack.get_rect(center=(int(windowWidth / 2 - windowWidth / 12), int(windowHeight / (24 / 23))))
        if attack_tb.collidepoint(pygame.mouse.get_pos()) and not currentTurn.acted:
            pygame.draw.rect(screen, 'Black', attack_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                             border_radius=int(windowWidth / 425))
            if pygame.mouse.get_pressed()[0]:
                pygame.mixer.Sound.play(select_sound)
                updateTurnState(2)
                pygame.mouse.set_pos(windowWidth / 33 * (currentTurn.currentX - 0.5),
                                     windowWidth / 33 * (currentTurn.currentY - 0.5) + cameraCenter)
        screen.blit(attack, attack_tb)
        if currentTurn.acted:
            ability = text(windowWidth / 35).render(currentTurn.abilityAction.name, False, army.armies['None'].color)
        else:
            ability = text(windowWidth / 35).render(currentTurn.abilityAction.name, False, 'White')
        ability_tb = ability.get_rect(center=(int(windowWidth / 2 + windowWidth / 12), int(windowHeight / (24 / 21))))
        if ability_tb.collidepoint(pygame.mouse.get_pos()) and not currentTurn.acted:
            pygame.draw.rect(screen, 'Black', ability_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                             border_radius=int(windowWidth / 425))
            if pygame.mouse.get_pressed()[0]:
                pygame.mixer.Sound.play(select_sound)
                updateTurnState(3)
                pygame.mouse.set_pos(windowWidth / 33 * (currentTurn.currentX - 0.5),
                                     windowWidth / 33 * (currentTurn.currentY - 0.5) + cameraCenter)
        screen.blit(ability, ability_tb)
        endTurn = text(windowWidth / 30).render('End Turn', False, 'White')
        endTurn_tb = endTurn.get_rect(center=(int(windowWidth / 2 + windowWidth / 12), int(windowHeight / (24 / 23))))
        if endTurn_tb.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, 'Black', endTurn_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                             border_radius=int(windowWidth / 425))
            if pygame.mouse.get_pressed()[0]:
                pygame.mixer.Sound.play(select_sound)
                currentTurn.moved = False
                currentTurn.acted = False
                nextTroop()
                pygame.mouse.set_pos((int(windowWidth / 2), int(windowHeight / (6 / 5)) - int(windowWidth / 64)))
        screen.blit(endTurn, endTurn_tb)
    if turnState == 1:
        showMovement(currentTurn)
    if turnState == 2:
        showAction(currentTurn, currentTurn.attackAction)
    if turnState == 3:
        showAction(currentTurn, currentTurn.abilityAction)
    if turnState == 4:
        global damageScreen
        global effectFrame
        global actions
        global effects
        effectFrame += 1
        if effectFrame < 60:
            screen.blit(
                actions.actionSprite.playAnimation(effects, int(effectFrame / 12), battleMap),
                (0, cameraCenter))
        else:
            if effectFrame == 60:
                damageScreen = actions.doAction(effects, currentTurn, battleMap)
            if effectFrame < 120:
                screen.blit(damageScreen, (0, cameraCenter))
            else:
                currentTurn.acted = True
                actions = None
                effects = {}
                effectFrame = 0
                updateTurnState(0)


def victoryScreen(faction="Nobody"):
    playMusic('inspiring-cinematic-ambient-116199.mp3')
    victoryImage = pygame.image.load('Images/victory.png').convert_alpha()
    victoryImage = pygame.transform.scale(victoryImage, (windowWidth, windowHeight))
    screen.blit(victoryImage, (0, 0))
    winnerTextB = text(windowWidth / 10).render('Victory for', False, 'Black')
    winnerText_tbB = winnerTextB.get_rect(
        center=(windowWidth / 2 + windowWidth / 128, windowHeight / 3 + windowWidth / 128))
    winnerText = text(windowWidth / 10).render('Victory for', False, 'White')
    winnerText_tb = winnerText.get_rect(center=(windowWidth / 2, windowHeight / 3))
    victorTextB = text(windowWidth / 10).render(str(faction), False, 'Black')
    victorText_tbB = victorTextB.get_rect(
        center=(windowWidth / 2 + windowWidth / 128, windowHeight / (3 / 2) + windowWidth / 128))
    victorText = text(windowWidth / 10).render(str(faction), False, 'White')
    victorText_tb = victorText.get_rect(center=(windowWidth / 2, windowHeight / (3 / 2)))
    screen.blit(winnerTextB, winnerText_tbB)
    screen.blit(winnerText, winnerText_tb)
    screen.blit(victorTextB, victorText_tbB)
    screen.blit(victorText, victorText_tb)
    showMenuButton(check=True)


while running:
    updateGameState(gameState)
    currentStep = steps[int((currentFrame % 40) / 10)]
    if gameState == 0:
        victors = 0
        for play in player.allPlayers:
            if play.controller != 2 and play.standing > 0:
                victors += 1
        if victors <= 1:
            victor = None
            for play in player.allPlayers:
                if play.controller != 2 and play.standing > 0:
                    victor = list(army.armies.keys())[list(army.armies.values()).index(play.faction)]
            gameState = 6
            continue
        nowGo, nextGo = advance()
        center = nowGo.currentY
        currentStep = steps[int((currentFrame % 60) / 15)]
        troopMap = renderMap(battleMap, currentStep)
        battleMap = pygame.transform.scale(battleMap, (windowWidth, windowWidth))
        tileSize = int(windowWidth / 33)
        cameraCenter = -int(center - 8) * tileSize
        if cameraCenter > 0:
            cameraCenter = 0
        elif cameraCenter < windowHeight - windowWidth:
            cameraCenter = windowHeight - windowWidth
        screen.blit(battleMap, (0, cameraCenter))
        screen.blit(troopMap, (0, cameraCenter))
        currentPlayer = None
        for controller in players.values():
            if controller.faction == army.armies[nowGo.allegiance]:
                currentPlayer = controller
                break
        showNext(nextGo)
        if currentPlayer.controller == 0:
            takeTurn(nowGo)
        elif currentPlayer.controller == 1:
            enemyAI.takeTurn(nowGo, screen, cameraCenter, troopMap)
        else:
            continue
        if turnState == 0:
            fullMap = text(windowWidth / 40).render('Full Map', False, 'Black')
            fullMap_tb = fullMap.get_rect(center=(windowWidth - windowWidth / 16 + int(windowWidth / 512),
                                                  windowHeight - windowHeight / 50 + int(windowWidth / 512)))
            screen.blit(fullMap, fullMap_tb)
            fullMap = text(windowWidth / 40).render('Full Map', False, 'White')
            fullMap_tb = fullMap.get_rect(center=(windowWidth - windowWidth / 16, windowHeight - windowHeight / 50))
            screen.blit(fullMap, fullMap_tb)
            if fullMap_tb.collidepoint(pygame.mouse.get_pos()):
                pygame.draw.rect(screen, 'Black', fullMap_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                                 border_radius=int(windowWidth / 425))
                fullMap = text(windowWidth / 40).render('Full Map', False, 'White')
                fullMap_tb = fullMap.get_rect(
                    center=(windowWidth - windowWidth / 16, windowHeight - windowHeight / 50))
                screen.blit(fullMap, fullMap_tb)
                if pygame.mouse.get_pressed()[0]:
                    background = pygame.image.load('Images/playerJoin.png').convert()
                    background = pygame.transform.scale(background, (windowWidth, windowHeight))
                    screen.blit(background, (0, 0))
                    mapView = pygame.transform.scale(renderMap(battleMap, currentStep), (windowHeight, windowHeight))
                    fullMap = mapView.get_rect(center=(int(windowWidth / 2), int(windowHeight / 2)))
                    screen.blit(mapView, fullMap)
        else:
            cancel = text(windowWidth / 40).render('Cancel', False, 'Black')
            cancel_tb = cancel.get_rect(center=(windowWidth - windowWidth / 16 + int(windowWidth / 512),
                                                windowHeight - windowHeight / 50 + int(windowWidth / 512)))
            screen.blit(cancel, cancel_tb)
            cancel = text(windowWidth / 40).render('Cancel', False, 'White')
            cancel_tb = cancel.get_rect(center=(windowWidth - windowWidth / 16, windowHeight - windowHeight / 50))
            screen.blit(cancel, cancel_tb)
            if cancel_tb.collidepoint(pygame.mouse.get_pos()):
                pygame.draw.rect(screen, 'Black', cancel_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                                 border_radius=int(windowWidth / 425))
                cancel = text(windowWidth / 40).render('Cancel', False, 'White')
                cancel_tb = cancel.get_rect(
                    center=(windowWidth - windowWidth / 16, windowHeight - windowHeight / 50))
                screen.blit(cancel, cancel_tb)
                if pygame.mouse.get_pressed()[0]:
                    pygame.mixer.Sound.play(select_sound)
                    updateTurnState(0)
        showMenuButton(check=True)
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == VIDEORESIZE:
            windowWidth, windowHeight = pygame.display.get_surface().get_size()
            sprite.updateWindowSize(windowWidth, windowHeight)
        if event.type == pygame.QUIT:
            pygame.mixer.music.stop()
    # flip() the display to put your work on screen
    pygame.display.flip()
    currentFrame += 1

pygame.quit()
