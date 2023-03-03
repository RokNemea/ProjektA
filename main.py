import pygame
from System.Load_Screen import pause_screen
from Entities.Player import Player

pygame.init()
screen = pygame.display.set_mode((1920, 1080))
pygame.display.set_caption('Project A: Secret of the Names')
clock = pygame.time.Clock()
game_running = True
player_gravity = -20

title = pygame.font.Font('font/Pixeltype.ttf', 50)
title_surface = title.render('Project A: Secret of the Names', False, 'Red')

sky = pygame.image.load('images/sky.png').convert_alpha()
sky = pygame.transform.scale(sky, (1920, 850))

"""
player_walk1 = pygame.image.load('images/Character/tile023.png').convert_alpha()
player_walk1 = pygame.transform.scale(player_walk1, (128, 128))
player_walk2 = pygame.image.load('images/Character/tile024.png').convert_alpha()
player_walk2 = pygame.transform.scale(player_walk2, (128, 128))
player_walk3 = pygame.image.load('images/Character/tile025.png').convert_alpha()
player_walk3 = pygame.transform.scale(player_walk3, (128, 128))
player_walk4 = pygame.image.load('images/Character/tile026.png').convert_alpha()
player_walk4 = pygame.transform.scale(player_walk4, (128, 128))
player_walk = [player_walk1, player_walk2, player_walk3, player_walk4]

player_jump1 = pygame.image.load('images/Character/tile027.png').convert_alpha()
player_jump1 = pygame.transform.scale(player_jump1, (128, 128))
player_jump2 = pygame.image.load('images/Character/tile028.png').convert_alpha()
player_jump2 = pygame.transform.scale(player_jump2, (128, 128))
player_jump3 = pygame.image.load('images/Character/tile029.png').convert_alpha()
player_jump3 = pygame.transform.scale(player_jump3, (128, 128))
player_jump4 = pygame.image.load('images/Character/tile030.png').convert_alpha()
player_jump4 = pygame.transform.scale(player_jump4, (128, 128))
player_jump = [player_jump1, player_jump2, player_jump3, player_jump4]

player_rect = player_walk1.get_rect(bottomleft = (1000, 850))
"""


player = pygame.sprite.GroupSingle()
player.add(Player())

ground_surface = pygame.image.load('images/ground.png').convert_alpha()
ground_surface = pygame.transform.smoothscale(ground_surface, (1920, 230))
ground_rect = ground_surface.get_rect(bottomleft=(0, 850))

while True:
    pause_screen()
    while game_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        screen.blit(sky, (0, 0))
        screen.blit(ground_surface, ground_rect)
        screen.blit(title_surface, (300, 50))
        player.draw(screen)
        player.update()

        pygame.display.update()
        clock.tick(60)
