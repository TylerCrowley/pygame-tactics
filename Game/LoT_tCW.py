import pygame
from pygame.locals import *
from font import *
from screenEffects import *
from unit import *
import pandas as pd
import time
import player
import army

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720), RESIZABLE)
pygame.display.set_caption('Legends of Threnor: The Chaos Wars')
icon = pygame.image.load('Images/icon.PNG').convert_alpha()
pygame.display.set_icon(icon)
clock = pygame.time.Clock()

# Game Start
running = True
dt = 0
currentFrame = 1
gameState = 1
currentTrack = 'The-White-Lion.mp3'
pygame.mixer.music.load('Music/' + currentTrack)
pygame.mixer.music.play(-1)

select_sound = pygame.mixer.Sound('Assets/Sounds/select.mp3')
hover_sound = pygame.mixer.Sound('Assets/Sounds/hover.mp3')

# Global variables
hovering = False
selectedArmyInspect = 0
selectedUnitInspect = 0
armies = {"Humans": army.Army(0, Color(17, 45, 89)), "Elves": army.Army(1, Color(191, 155, 48)),
          "Dwarves": army.Army(2, Color(64, 64, 64)), "Orcs": army.Army(3, Color(66, 138, 42)),
          "Beasts": army.Army(4, Color(157, 35, 58)), "Monsters": army.Army(4, Color(68, 56, 84)),
          "None": army.Army(4, Color(128, 128, 128))}

steps = [0, 1, 2, 1]
currentStep = steps[0]

windowWidth, windowHeight = pygame.display.get_surface().get_size()

# Units
units = {}

unitsFile = pd.ExcelFile('units.xls').parse().values.flatten().tolist()
for unit in (zip(*[iter(unitsFile)] * 27)):
    # Add each unit object to the diction, the key is the unitID
    units.update({unit[0]: Unit(unit[1:])})

players = {"Player1": player.Player(armies["Humans"], 0, False), "Player2": player.Player(armies["Elves"], 0, False),
           "Player3": player.Player(armies["Orcs"], 0, False), "Player4": player.Player(armies["Beasts"], 0, False)}


def updateGameState(state):
    # Game States:
    # 0 - Main Loop
    # 1 - Main Menu
    # 2 - Units
    # 3 - Threnor Units
    # 4 - Chaos Units
    # 5 - Player Join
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


def playMusic(filename):
    global currentTrack
    if filename == currentTrack:
        return
    else:
        pygame.mixer.fadeout(1000)
        currentTrack = filename
        pygame.mixer.music.load('Music/' + currentTrack)
        pygame.mixer.music.play(-1)


def showMenuButton():
    global gameState

    menuButton = text(windowWidth / 40).render('Main Menu', False, 'Black')
    menuButton_tb = menuButton.get_rect(center=(
        int(windowWidth / 14) + int(windowWidth / 512), windowHeight - int(windowHeight / 50) + int(windowWidth / 512)))
    screen.blit(menuButton, menuButton_tb)

    menuButton = text(windowWidth / 40).render('Main Menu', False, 'White')
    menuButton_tb = menuButton.get_rect(center=(windowWidth / 14, windowHeight - windowHeight / 50))
    screen.blit(menuButton, menuButton_tb)
    if menuButton_tb.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, 'Black', menuButton_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                         border_radius=3)
        menuButton = text(windowWidth / 40).render('Main Menu', False, 'White')
        menuButton_tb = menuButton.get_rect(center=(windowWidth / 14, windowHeight - windowHeight / 50))
        screen.blit(menuButton, menuButton_tb)
        if pygame.mouse.get_pressed()[0]:
            pygame.mixer.Sound.play(select_sound)
            gameState = 1
            fade(screen, 'Images/MainMenu3.jpg')
            return


def showBackButton(prev, previmg):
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
            gameState = prev
            fade(screen, previmg)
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
            fadeout(screen)
            running = False
            return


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
        chooseYourSide = text(windowWidth / 15).render('Choose your side', False, armies["None"].color)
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
    global armies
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
        showClassGuide(armies["Humans"].color)
        showUnitStats(selectedUnitInspect, armies["Humans"].color)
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
        showClassGuide(armies["Elves"].color)
        showUnitStats(selectedUnitInspect, armies["Elves"].color)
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
        showClassGuide(armies["Dwarves"].color)
        showUnitStats(selectedUnitInspect, armies["Dwarves"].color)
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
    global armies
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
        showClassGuide(armies["Orcs"].color)
        showUnitStats(selectedUnitInspect, armies["Orcs"].color)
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
        showClassGuide(armies["Beasts"].color)
        showUnitStats(selectedUnitInspect, armies["Beasts"].color)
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
        showClassGuide(armies["Monsters"].color)
        showUnitStats(selectedUnitInspect, armies["Monsters"].color)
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

    unitAttack = text(windowWidth / 40).render(str(units[unitID].attackAction.name), False, 'White')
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

    unitAbility = text(windowWidth / 40).render(str(units[unitID].abilityAction.name), False, 'White')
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
        player1 = text(windowWidth / 25).render('Player 1', False, armies["None"].color)
    else:
        player1 = text(windowWidth / 25).render('Player 1', False, 'White')
    player1_tb = player1.get_rect(center=(int(windowWidth / 4), int(windowHeight / 8)))
    screen.blit(player1, player1_tb)

    if players["Player1"].ready:
        playerReady = text(windowWidth / 50).render('Confirm', False, 'White')
    else:
        playerReady = text(windowWidth / 50).render('Confirm', False, armies["None"].color)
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
        p1p = text(windowWidth / 40).render('Player', False, armies["None"].color)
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
        p1a = text(windowWidth / 40).render('AI', False, armies["None"].color)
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
        p1n = text(windowWidth / 40).render('None', False, armies["None"].color)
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

    if players["Player1"].faction == armies["Humans"] and players["Player1"].controller != 2:
        p1human = text(windowWidth / 40).render('Humans', False, 'White')
    else:
        p1human = text(windowWidth / 40).render('Humans', False, armies["None"].color)
    p1human_tb = p1human.get_rect(
        center=(int(windowWidth / 4) - int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 8))
    pygame.draw.rect(screen, armies["Humans"].color, p1human_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1human, p1human_tb)
    if p1human_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Humans"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player1"].faction = armies["Humans"]

    if players["Player1"].faction == armies["Elves"] and players["Player1"].controller != 2:
        p1elves = text(windowWidth / 40).render('Elves', False, 'White')
    else:
        p1elves = text(windowWidth / 40).render('Elves', False, armies["None"].color)
    p1elves_tb = p1elves.get_rect(
        center=(int(windowWidth / 4) - int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 11))
    pygame.draw.rect(screen, armies["Elves"].color, p1elves_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1elves, p1elves_tb)
    if p1elves_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Elves"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player1"].faction = armies["Elves"]

    if players["Player1"].faction == armies["Dwarves"] and players["Player1"].controller != 2:
        p1dwarves = text(windowWidth / 40).render('Dwarves', False, 'White')
    else:
        p1dwarves = text(windowWidth / 40).render('Dwarves', False, armies["None"].color)
    p1dwarves_tb = p1dwarves.get_rect(
        center=(int(windowWidth / 4) - int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 14))
    pygame.draw.rect(screen, armies["Dwarves"].color,
                     p1dwarves_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1dwarves, p1dwarves_tb)
    if p1dwarves_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Dwarves"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player1"].faction = armies["Dwarves"]

    if players["Player1"].faction == armies["Orcs"] and players["Player1"].controller != 2:
        p1orcs = text(windowWidth / 40).render('Orcs', False, 'White')
    else:
        p1orcs = text(windowWidth / 40).render('Orcs', False, armies["None"].color)
    p1orcs_tb = p1orcs.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 8))
    pygame.draw.rect(screen, armies["Orcs"].color, p1orcs_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1orcs, p1orcs_tb)
    if p1orcs_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Orcs"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player1"].faction = armies["Orcs"]

    if players["Player1"].faction == armies["Beasts"] and players["Player1"].controller != 2:
        p1beasts = text(windowWidth / 40).render('Beasts', False, 'White')
    else:
        p1beasts = text(windowWidth / 40).render('Beasts', False, armies["None"].color)
    p1beasts_tb = p1beasts.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 11))
    pygame.draw.rect(screen, armies["Beasts"].color,
                     p1beasts_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1beasts, p1beasts_tb)
    if p1beasts_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Beasts"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player1"].faction = armies["Beasts"]

    if players["Player1"].faction == armies["Monsters"] and players["Player1"].controller != 2:
        p1monsters = text(windowWidth / 40).render('Monsters', False, 'White')
    else:
        p1monsters = text(windowWidth / 40).render('Monsters', False, armies["None"].color)
    p1monsters_tb = p1monsters.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 14))
    pygame.draw.rect(screen, armies["Monsters"].color,
                     p1monsters_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1monsters, p1monsters_tb)
    if p1monsters_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Monsters"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player1"].faction = armies["Monsters"]

    # ------------------------------------------------------------------------------------------

    player2 = text(windowWidth / 25).render('Player 2', False, 'Black')
    player2_tb = player2.get_rect(
        center=(int(windowWidth / (4 / 3)) + int(windowWidth / 512), int(windowHeight / 8) + int(windowWidth / 512)))
    screen.blit(player2, player2_tb)
    if players["Player2"].controller == 2:
        player2 = text(windowWidth / 25).render('Player 2', False, armies["None"].color)
    else:
        player2 = text(windowWidth / 25).render('Player 2', False, 'White')
    player2_tb = player2.get_rect(center=(int(windowWidth / (4 / 3)), int(windowHeight / 8)))
    screen.blit(player2, player2_tb)

    if players["Player2"].ready:
        playerReady = text(windowWidth / 50).render('Confirm', False, 'White')
    else:
        playerReady = text(windowWidth / 50).render('Confirm', False, armies["None"].color)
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
        p1p = text(windowWidth / 40).render('Player', False, armies["None"].color)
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
        p1a = text(windowWidth / 40).render('AI', False, armies["None"].color)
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
        p1n = text(windowWidth / 40).render('None', False, armies["None"].color)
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

    if players["Player2"].faction == armies["Humans"] and players["Player2"].controller != 2:
        p1human = text(windowWidth / 40).render('Humans', False, 'White')
    else:
        p1human = text(windowWidth / 40).render('Humans', False, armies["None"].color)
    p1human_tb = p1human.get_rect(
        center=(int(windowWidth / (4 / 3)) - int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 8))
    pygame.draw.rect(screen, armies["Humans"].color, p1human_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1human, p1human_tb)
    if p1human_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Humans"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player2"].faction = armies["Humans"]

    if players["Player2"].faction == armies["Elves"] and players["Player2"].controller != 2:
        p1elves = text(windowWidth / 40).render('Elves', False, 'White')
    else:
        p1elves = text(windowWidth / 40).render('Elves', False, armies["None"].color)
    p1elves_tb = p1elves.get_rect(center=(
        int(windowWidth / (4 / 3)) - int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 11))
    pygame.draw.rect(screen, armies["Elves"].color, p1elves_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1elves, p1elves_tb)
    if p1elves_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Elves"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player2"].faction = armies["Elves"]

    if players["Player2"].faction == armies["Dwarves"] and players["Player2"].controller != 2:
        p1dwarves = text(windowWidth / 40).render('Dwarves', False, 'White')
    else:
        p1dwarves = text(windowWidth / 40).render('Dwarves', False, armies["None"].color)
    p1dwarves_tb = p1dwarves.get_rect(center=(
        int(windowWidth / (4 / 3)) - int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 14))
    pygame.draw.rect(screen, armies["Dwarves"].color,
                     p1dwarves_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1dwarves, p1dwarves_tb)
    if p1dwarves_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Dwarves"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player2"].faction = armies["Dwarves"]

    if players["Player2"].faction == armies["Orcs"] and players["Player2"].controller != 2:
        p1orcs = text(windowWidth / 40).render('Orcs', False, 'White')
    else:
        p1orcs = text(windowWidth / 40).render('Orcs', False, armies["None"].color)
    p1orcs_tb = p1orcs.get_rect(
        center=(int(windowWidth / (4 / 3)) + int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 8))
    pygame.draw.rect(screen, armies["Orcs"].color, p1orcs_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1orcs, p1orcs_tb)
    if p1orcs_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Orcs"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player2"].faction = armies["Orcs"]

    if players["Player2"].faction == armies["Beasts"] and players["Player2"].controller != 2:
        p1beasts = text(windowWidth / 40).render('Beasts', False, 'White')
    else:
        p1beasts = text(windowWidth / 40).render('Beasts', False, armies["None"].color)
    p1beasts_tb = p1beasts.get_rect(center=(
        int(windowWidth / (4 / 3)) + int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 11))
    pygame.draw.rect(screen, armies["Beasts"].color,
                     p1beasts_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1beasts, p1beasts_tb)
    if p1beasts_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Beasts"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player2"].faction = armies["Beasts"]

    if players["Player2"].faction == armies["Monsters"] and players["Player2"].controller != 2:
        p1monsters = text(windowWidth / 40).render('Monsters', False, 'White')
    else:
        p1monsters = text(windowWidth / 40).render('Monsters', False, armies["None"].color)
    p1monsters_tb = p1monsters.get_rect(center=(
        int(windowWidth / (4 / 3)) + int(windowWidth / 16), int(windowHeight / 8) + int(windowHeight / 48) * 14))
    pygame.draw.rect(screen, armies["Monsters"].color,
                     p1monsters_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1monsters, p1monsters_tb)
    if p1monsters_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Monsters"]) and players["Player1"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player2"].faction = armies["Monsters"]

    # ------------------------------------------------------------------------------------------

    player3 = text(windowWidth / 25).render('Player 3', False, 'Black')
    player3_tb = player3.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 512), int(windowHeight / 2) + int(windowWidth / 512)))
    screen.blit(player3, player3_tb)
    if players["Player3"].controller == 2:
        player3 = text(windowWidth / 25).render('Player 3', False, armies["None"].color)
    else:
        player3 = text(windowWidth / 25).render('Player 3', False, 'White')
    player3_tb = player3.get_rect(center=(int(windowWidth / 4), int(windowHeight / 2)))
    screen.blit(player3, player3_tb)

    if players["Player3"].ready:
        playerReady = text(windowWidth / 50).render('Confirm', False, 'White')
    else:
        playerReady = text(windowWidth / 50).render('Confirm', False, armies["None"].color)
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
        p1p = text(windowWidth / 40).render('Player', False, armies["None"].color)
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
        p1a = text(windowWidth / 40).render('AI', False, armies["None"].color)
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
        p1n = text(windowWidth / 40).render('None', False, armies["None"].color)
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

    if players["Player3"].faction == armies["Humans"] and players["Player3"].controller != 2:
        p1human = text(windowWidth / 40).render('Humans', False, 'White')
    else:
        p1human = text(windowWidth / 40).render('Humans', False, armies["None"].color)
    p1human_tb = p1human.get_rect(
        center=(int(windowWidth / 4) - int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 8))
    pygame.draw.rect(screen, armies["Humans"].color, p1human_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1human, p1human_tb)
    if p1human_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Humans"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player3"].faction = armies["Humans"]

    if players["Player3"].faction == armies["Elves"] and players["Player3"].controller != 2:
        p1elves = text(windowWidth / 40).render('Elves', False, 'White')
    else:
        p1elves = text(windowWidth / 40).render('Elves', False, armies["None"].color)
    p1elves_tb = p1elves.get_rect(
        center=(int(windowWidth / 4) - int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 11))
    pygame.draw.rect(screen, armies["Elves"].color, p1elves_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1elves, p1elves_tb)
    if p1elves_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Elves"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player3"].faction = armies["Elves"]

    if players["Player3"].faction == armies["Dwarves"] and players["Player3"].controller != 2:
        p1dwarves = text(windowWidth / 40).render('Dwarves', False, 'White')
    else:
        p1dwarves = text(windowWidth / 40).render('Dwarves', False, armies["None"].color)
    p1dwarves_tb = p1dwarves.get_rect(
        center=(int(windowWidth / 4) - int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 14))
    pygame.draw.rect(screen, armies["Dwarves"].color,
                     p1dwarves_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1dwarves, p1dwarves_tb)
    if p1dwarves_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Dwarves"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player3"].faction = armies["Dwarves"]

    if players["Player3"].faction == armies["Orcs"] and players["Player3"].controller != 2:
        p1orcs = text(windowWidth / 40).render('Orcs', False, 'White')
    else:
        p1orcs = text(windowWidth / 40).render('Orcs', False, armies["None"].color)
    p1orcs_tb = p1orcs.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 8))
    pygame.draw.rect(screen, armies["Orcs"].color, p1orcs_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1orcs, p1orcs_tb)
    if p1orcs_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Orcs"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player3"].faction = armies["Orcs"]

    if players["Player3"].faction == armies["Beasts"] and players["Player3"].controller != 2:
        p1beasts = text(windowWidth / 40).render('Beasts', False, 'White')
    else:
        p1beasts = text(windowWidth / 40).render('Beasts', False, armies["None"].color)
    p1beasts_tb = p1beasts.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 11))
    pygame.draw.rect(screen, armies["Beasts"].color,
                     p1beasts_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1beasts, p1beasts_tb)
    if p1beasts_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Beasts"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player3"].faction = armies["Beasts"]

    if players["Player3"].faction == armies["Monsters"] and players["Player3"].controller != 2:
        p1monsters = text(windowWidth / 40).render('Monsters', False, 'White')
    else:
        p1monsters = text(windowWidth / 40).render('Monsters', False, armies["None"].color)
    p1monsters_tb = p1monsters.get_rect(
        center=(int(windowWidth / 4) + int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 14))
    pygame.draw.rect(screen, armies["Monsters"].color,
                     p1monsters_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1monsters, p1monsters_tb)
    if p1monsters_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Monsters"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player3"].faction = armies["Monsters"]

    # ------------------------------------------------------------------------------------------

    player4 = text(windowWidth / 25).render('Player 4', False, 'Black')
    player4_tb = player4.get_rect(
        center=(int(windowWidth / (4 / 3)) + int(windowWidth / 512), int(windowHeight / 2) + int(windowWidth / 512)))
    screen.blit(player4, player4_tb)
    if players["Player4"].controller == 2:
        player4 = text(windowWidth / 25).render('Player 4', False, armies["None"].color)
    else:
        player4 = text(windowWidth / 25).render('Player 4', False, 'White')
    player4_tb = player4.get_rect(center=(int(windowWidth / (4 / 3)), int(windowHeight / 2)))
    screen.blit(player4, player4_tb)

    if players["Player4"].ready:
        playerReady = text(windowWidth / 50).render('Confirm', False, 'White')
    else:
        playerReady = text(windowWidth / 50).render('Confirm', False, armies["None"].color)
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
        p1p = text(windowWidth / 40).render('Player', False, armies["None"].color)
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
        p1a = text(windowWidth / 40).render('AI', False, armies["None"].color)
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
        p1n = text(windowWidth / 40).render('None', False, armies["None"].color)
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

    if players["Player4"].faction == armies["Humans"] and players["Player4"].controller != 2:
        p1human = text(windowWidth / 40).render('Humans', False, 'White')
    else:
        p1human = text(windowWidth / 40).render('Humans', False, armies["None"].color)
    p1human_tb = p1human.get_rect(
        center=(int(windowWidth / (4 / 3)) - int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 8))
    pygame.draw.rect(screen, armies["Humans"].color, p1human_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1human, p1human_tb)
    if p1human_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Humans"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player4"].faction = armies["Humans"]

    if players["Player4"].faction == armies["Elves"] and players["Player4"].controller != 2:
        p1elves = text(windowWidth / 40).render('Elves', False, 'White')
    else:
        p1elves = text(windowWidth / 40).render('Elves', False, armies["None"].color)
    p1elves_tb = p1elves.get_rect(center=(
        int(windowWidth / (4 / 3)) - int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 11))
    pygame.draw.rect(screen, armies["Elves"].color, p1elves_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1elves, p1elves_tb)
    if p1elves_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Elves"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player4"].faction = armies["Elves"]

    if players["Player4"].faction == armies["Dwarves"] and players["Player4"].controller != 2:
        p1dwarves = text(windowWidth / 40).render('Dwarves', False, 'White')
    else:
        p1dwarves = text(windowWidth / 40).render('Dwarves', False, armies["None"].color)
    p1dwarves_tb = p1dwarves.get_rect(center=(
        int(windowWidth / (4 / 3)) - int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 14))
    pygame.draw.rect(screen, armies["Dwarves"].color,
                     p1dwarves_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1dwarves, p1dwarves_tb)
    if p1dwarves_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Dwarves"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player4"].faction = armies["Dwarves"]

    if players["Player4"].faction == armies["Orcs"] and players["Player4"].controller != 2:
        p1orcs = text(windowWidth / 40).render('Orcs', False, 'White')
    else:
        p1orcs = text(windowWidth / 40).render('Orcs', False, armies["None"].color)
    p1orcs_tb = p1orcs.get_rect(
        center=(int(windowWidth / (4 / 3)) + int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 8))
    pygame.draw.rect(screen, armies["Orcs"].color, p1orcs_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1orcs, p1orcs_tb)
    if p1orcs_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Orcs"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player4"].faction = armies["Orcs"]

    if players["Player4"].faction == armies["Beasts"] and players["Player4"].controller != 2:
        p1beasts = text(windowWidth / 40).render('Beasts', False, 'White')
    else:
        p1beasts = text(windowWidth / 40).render('Beasts', False, armies["None"].color)
    p1beasts_tb = p1beasts.get_rect(center=(
        int(windowWidth / (4 / 3)) + int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 11))
    pygame.draw.rect(screen, armies["Beasts"].color,
                     p1beasts_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1beasts, p1beasts_tb)
    if p1beasts_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Beasts"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player4"].faction = armies["Beasts"]

    if players["Player4"].faction == armies["Monsters"] and players["Player4"].controller != 2:
        p1monsters = text(windowWidth / 40).render('Monsters', False, 'White')
    else:
        p1monsters = text(windowWidth / 40).render('Monsters', False, armies["None"].color)
    p1monsters_tb = p1monsters.get_rect(center=(
        int(windowWidth / (4 / 3)) + int(windowWidth / 16), int(windowHeight / 2) + int(windowHeight / 48) * 14))
    pygame.draw.rect(screen, armies["Monsters"].color,
                     p1monsters_tb.inflate(int(windowWidth / 192), int(windowWidth / 192)),
                     border_radius=int(windowWidth / 425))
    screen.blit(p1monsters, p1monsters_tb)
    if p1monsters_tb.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0] and player.isAvailable(
            armies["Monsters"]) and players["Player4"].controller != 2:
        pygame.mixer.Sound.play(select_sound)
        players["Player4"].faction = armies["Monsters"]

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
            battleBegin = text(windowWidth / 20).render('TO BATTLE', False, armies["None"].color)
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
                gameState = 0
                # fade(screen, 'Images/playerJoin.png')
                return
    else:
        battleBegin = text(windowWidth / 20).render('TO BATTLE', False, armies["None"].color)
        battleBegin_tb = battleBegin.get_rect(center=(int(windowWidth / 2), int(windowHeight / 3)))
        screen.blit(battleBegin, battleBegin_tb)

    showMenuButton()


battleMap = pygame.image.load('Images/SeniorProjectMap.png').convert_alpha()
center = 17

while running:
    updateGameState(gameState)
    # poll for events
    if gameState == 0:
        battleMap = pygame.transform.scale(battleMap, (windowWidth, windowWidth))
        tileSize = int(windowWidth / 33)
        cameraCenter = -int(center - 8) * tileSize
        if cameraCenter > 0:
            cameraCenter = 0
        elif cameraCenter < windowHeight - windowWidth:
            cameraCenter = windowHeight - windowWidth

        screen.blit(battleMap, (0, cameraCenter))

        fullMap = text(windowWidth / 40).render('Full Map', False, 'White')
        fullMap_tb = fullMap.get_rect(center=(windowWidth - windowWidth / 16, windowHeight - windowHeight / 50))
        screen.blit(fullMap, fullMap_tb)
        if fullMap_tb.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, 'Black', fullMap_tb.inflate(int(windowWidth / 128), int(windowWidth / 128)),
                             border_radius=3)
            fullMap = text(windowWidth / 40).render('Full Map', False, 'White')
            fullMap_tb = fullMap.get_rect(
                center=(windowWidth - windowWidth / 16, windowHeight - windowHeight / 50))
            screen.blit(fullMap, fullMap_tb)
            if pygame.mouse.get_pressed()[0]:
                background = pygame.image.load('Images/playerJoin.png').convert()
                background = pygame.transform.scale(background, (windowWidth, windowHeight))
                screen.blit(background, (0, 0))
                mapViewImg = pygame.image.load('Images/SeniorProjectMap.png').convert_alpha()
                mapView = pygame.transform.scale(mapViewImg, (windowHeight, windowHeight))
                fullMap = mapView.get_rect(center=(int(windowWidth / 2), int(windowHeight / 2)))
                screen.blit(mapView, fullMap)

    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == VIDEORESIZE:
            windowWidth, windowHeight = pygame.display.get_surface().get_size()
            sprite.updateWindowSize(windowWidth, windowHeight)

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
    currentStep = steps[int((currentFrame % 60) / 15)]

pygame.quit()
