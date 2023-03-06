import pygame
from System.main_game import main_game

pygame.init()
window = pygame.display.set_mode((1920, 1080))

main_game(window, pygame)


