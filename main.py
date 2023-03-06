import pygame
from Entities.Player import Player
from System.main_game import main_game

pygame.init()
window = pygame.display.set_mode((1920, 1080))
pygame.display.set_caption('Project A: Secret of the Names')
clock = pygame.time.Clock()
game_running = True

title = pygame.font.Font('font/Pixeltype.ttf', 50)
title_surface = title.render('Project A: Secret of the Names', False, 'Red')

sky = pygame.image.load('images/sky.png').convert_alpha()
sky = pygame.transform.scale(sky, (1920, 850))

player = pygame.sprite.GroupSingle()
player.add(Player())

ground_surface = pygame.image.load('images/ground.png').convert_alpha()
ground_surface = pygame.transform.smoothscale(ground_surface, (1920, 230))
ground_rect = ground_surface.get_rect(bottomleft=(0, 850))

main_game(window, pygame)
