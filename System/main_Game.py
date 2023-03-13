import pygame
from pygame.locals import *
from Entities.Obstacle import Obstacle
from Entities.Player import Player
import System.pause_Screen

pygame.init()
global returnvalue


def main_game(screen, pgame):
    global returnvalue
    returnvalue = ''
    paused = False
    clock = pgame.time.Clock()

    sky = pgame.image.load('images/sky.png').convert_alpha()
    sky = pgame.transform.scale(sky, (1920, 1080))

    obstacles = pgame.sprite.Group()
    player = pgame.sprite.GroupSingle()
    player1 = Player(1, obstacles)
    player.add(player1)
    game_running = True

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

    while game_running:
        for event in pgame.event.get():
            if event.type == pgame.QUIT:
                pgame.quit()
                exit()
            keys = pgame.key.get_pressed()
            if keys[pgame.K_ESCAPE]:
                paused = True
            if keys[pgame.K_BACKSPACE]:
                returnvalue = 'game'
                game_running = False
            if keys[pgame.K_SPACE]:
                returnvalue = 'postGame'
                game_running = False

        screen.blit(sky, (0, 0))
        player.draw(screen)
        player.update()
        pygame.draw.rect(screen, (255, 0, 0), player1.rect, 5)
        pygame.draw.rect(screen, (180, 180, 180), Rect(player1.rect.x, player1.rect.y - 20, player1.rect.width, 10))
        pygame.draw.rect(screen, (255 - 255 * player1.hp / player1.hpMax, 255 * player1.hp / player1.hpMax, 0),
                         Rect(player1.rect.x, player1.rect.y - 20, player1.rect.width * player1.hp / player1.hpMax,
                              10))

        obstacles.draw(screen)
        if paused:
            next_screen = System.pause_Screen.pause_screen(screen, pgame)
            if next_screen == 'menu':
                game_running = False
                returnvalue = next_screen
            else:
                paused = not paused

        pgame.display.update()
        clock.tick(60)
    return returnvalue
