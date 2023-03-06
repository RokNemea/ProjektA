import pygame
from System.pause_Screen import pause_screen
from Entities.Player import Player

pygame.init()

screen = pygame.display.set_mode((1920, 1080))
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

def main_game(screen, game):
    while True:
        while game_running:
            for event in game.event.get():
                if event.type == game.QUIT:
                    game.quit()
                    exit()
                keys = game.key.get_pressed()
                if keys[game.K_ESCAPE]:
                    print('escape')
                    pause_screen(screen, game)

            screen.blit(sky, (0, 0))
            screen.blit(ground_surface, ground_rect)
            screen.blit(title_surface, (300, 50))
            player.draw(screen)
            player.update()

            game.display.update()
            clock.tick(60)

