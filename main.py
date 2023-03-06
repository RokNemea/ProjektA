import pygame
from System.Load_Screen import pause_screen
from Entities.Player import Player
from Entities.Obstacle import Obstacle
from pygame.locals import *
from System.main_game import main_game

pygame.init()
window = pygame.display.set_mode((1920, 1080))
pygame.display.set_caption('Project A: Secret of the Names')
clock = pygame.time.Clock()
game_running = True

title = pygame.font.Font('font/Pixeltype.ttf', 50)
title_surface = title.render('Project A: Secret of the Names', False, 'Red')

sky = pygame.image.load('images/sky.png').convert_alpha()
sky = pygame.transform.scale(sky, (1920, 1080))

obstacles = pygame.sprite.Group()
player = pygame.sprite.GroupSingle()
player1 = Player(1, obstacles)
player.add(player1)

with open('maps/map1.txt', 'r') as mapfile:
    y = 0
    for line in mapfile:
        x = 0
        for symbol in line:
            if symbol == "S":
                obstacles.add(Obstacle("stone", x, y, 50, 50))
            elif symbol == "D":
                obstacles.add(Obstacle("dirt", x, y, 50, 50))
            elif symbol == "G":
                obstacles.add(Obstacle("grass", x, y, 50, 50))
            x += 50
        y += 50

main_game(window, pygame)
while True:
    pause_screen()
    while game_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        screen.blit(sky, (0, 0))
        screen.blit(title_surface, (300, 50))
        player.draw(screen)
        player.update()
        pygame.draw.rect(screen, (255, 0, 0), player1.rect, 5)
        pygame.draw.rect(screen, (180, 180, 180), Rect(player1.rect.x, player1.rect.y-20, player1.rect.width, 10))
        pygame.draw.rect(screen, (255-255*player1.hp/player1.hpMax, 255*player1.hp/player1.hpMax, 0), Rect(player1.rect.x, player1.rect.y - 20, player1.rect.width*player1.hp/player1.hpMax, 10))

        obstacles.draw(screen)

        pygame.display.update()
        clock.tick(60)
