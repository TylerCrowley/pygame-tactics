import pygame


def fadeOut(screen):
    opacity = 0
    alphaSurface = pygame.Surface(pygame.display.get_surface().get_size())
    alphaSurface.fill((0, 0, 0, 255))
    while opacity <= 255:
        alphaSurface = pygame.Surface(pygame.display.get_surface().get_size())
        alphaSurface.set_alpha(opacity)
        screen.blit(alphaSurface, (0, 0))
        opacity += 1
        pygame.display.flip()


def fadeIn(screen, image):
    opacity = 0
    alphaSurface = pygame.image.load(image).convert()
    alphaSurface = pygame.transform.scale(alphaSurface, pygame.display.get_surface().get_size())
    alphaSurface.set_alpha(opacity)
    while opacity <= 255:
        alphaSurface = pygame.transform.scale(alphaSurface, pygame.display.get_surface().get_size())
        alphaSurface.set_alpha(opacity)
        screen.blit(alphaSurface, (0, 0))
        opacity += 1
        pygame.display.flip()


def fade(screen, image):
    fadeOut(screen)
    fadeIn(screen, image)
