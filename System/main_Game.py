import pygame
from Entities.Player import Player
import System.pause_Screen
from Entities.Obstacle import Obstacle
from pygame.locals import *

pygame.init()

screen = pygame.display.set_mode((1920, 1080))
pygame.display.set_caption('Project A: Secret of the Names')
clock = pygame.time.Clock()

title = pygame.font.Font('font/Pixeltype.ttf', 50)
title_surface = title.render('Project A: Secret of the Names', False, 'Red')

sky = pygame.image.load('images/sky.png').convert_alpha()
sky = pygame.transform.scale(sky, (1920, 1080))

obstacles = pygame.sprite.Group()
decorations = pygame.sprite.Group()
player = pygame.sprite.GroupSingle()
player1 = Player(1, obstacles)
player.add(player1)


def main_game(screen, pgame, mapId, renderDistance):
    game_running = True
    paused = False
    global returnvalue
    returnvalue = ''
    frame = 0
    spawn_x = 0
    spawn_y_bottom = 0
    obstacle_list = []
    decoration_list = []
    with open(f'maps/map{mapId}.txt', 'r') as mapfile:
        Array2D = []
        for y in mapfile:
            Array2D.append(y)
        for y in range(len(Array2D)):
            for x in range(len(Array2D[0]) - 1):
                if Array2D[y][x] == "-":
                    i = x + 1
                    amount = ""
                    while Array2D[y][i].isdigit():
                        amount += Array2D[y][i]
                        i += 1
                    if Array2D[y][i] == "G":
                        obstacle_list.append(
                            Obstacle("grass", (x + 1) * 50 - 50, (y + 1) * 50 - 50, int(amount) * 50, 50))
                    elif Array2D[y][i] == "g":
                        decoration_list.append(
                            Obstacle("grass", (x + 1) * 50 - 50, (y + 1) * 50 - 50, int(amount) * 50, 50))

                    elif Array2D[y][i] == "S":
                        obstacle_list.append(
                            Obstacle("stone", (x + 1) * 50 - 50, (y + 1) * 50 - 50, int(amount) * 50, 50))
                    elif Array2D[y][i] == "s":
                        decoration_list.append(
                            Obstacle("stone", (x + 1) * 50 - 50, (y + 1) * 50 - 50, int(amount) * 50, 50))

                    elif Array2D[y][i] == "D":
                        obstacle_list.append(
                            Obstacle("dirt", (x + 1) * 50 - 50, (y + 1) * 50 - 50, int(amount) * 50, 50))
                    elif Array2D[y][i] == "d":
                        decoration_list.append(
                            Obstacle("dirt", (x + 1) * 50 - 50, (y + 1) * 50 - 50, int(amount) * 50, 50))

                    Array2D[y] = Array2D[y][:i] + "." + Array2D[y][i + 1:]

                if Array2D[y][x] == "|":
                    i = y + 1
                    amount = ""
                    while Array2D[i][x].isdigit():
                        amount += Array2D[i][x]
                        i += 1
                    if Array2D[i][x] == "G":
                        obstacle_list.append(
                            Obstacle("grass", (x + 1) * 50 - 50, (y + 1) * 50 - 50, 50, int(amount) * 50))
                    Array2D[i] = Array2D[i][:x] + "." + Array2D[i][x + 1:]

                elif Array2D[y][x] == "P":
                    spawn_x = (x + 1) * 50
                    spawn_y_bottom = (y + 1) * 50

                elif Array2D[y][x] == "S":
                    obstacle_list.append(Obstacle("stone", (x + 1) * 50 - 50, (y + 1) * 50 - 50, 50, 50))
                elif Array2D[y][x] == "s":
                    decoration_list.append(Obstacle("stone", (x + 1) * 50 - 50, (y + 1) * 50 - 50, 50, 50))

                elif Array2D[y][x] == "D":
                    obstacle_list.append(Obstacle("dirt", (x + 1) * 50 - 50, (y + 1) * 50 - 50, 50, 50))
                elif Array2D[y][x] == "d":
                    decoration_list.append(Obstacle("dirt", (x + 1) * 50 - 50, (y + 1) * 50 - 50, 50, 50))

                elif Array2D[y][x] == "G":
                    obstacle_list.append(Obstacle("grass", (x + 1) * 50 - 50, (y + 1) * 50 - 50, 50, 50))
                elif Array2D[y][x] == "g":
                    decoration_list.append(Obstacle("grass", (x + 1) * 50 - 50, (y + 1) * 50 - 50, 50, 50))

    player1.set_position(spawn_x, spawn_y_bottom - player1.height)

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

        if paused:
            next_screen = System.pause_Screen.pause_screen(screen, pgame)
            if next_screen == 'menu':
                game_running = False
                returnvalue = next_screen
            else:
                paused = not paused

        screen.blit(sky, (0, 0))
        player.update()

        # only render obstacles and decorations within render distance
        # objects not immediately removed once out of render distance
        # each only calculated 4 times a second, not in same frame
        if frame % 15 == 0:
            for obstacle in obstacle_list:
                if player1.rect.y + player1.height < obstacle.y - int(renderDistance * 1.2) \
                        or player1.rect.y > obstacle.y + obstacle.height + int(renderDistance * 1.2) \
                        or player1.rect.x + player1.width < obstacle.x - int(renderDistance * 1.2) \
                        or player1.rect.x > obstacle.x + obstacle.width + int(renderDistance * 1.2):
                    obstacles.remove(obstacle)

                if player1.rect.y + player1.height > obstacle.y - renderDistance \
                        and player1.rect.y < obstacle.y + obstacle.height + renderDistance \
                        and player1.rect.x + player1.width > obstacle.x - renderDistance \
                        and player1.rect.x < obstacle.x + obstacle.width + renderDistance:
                    obstacles.add(obstacle)

        elif frame % 15 == 1:
            for decoration in decoration_list:
                if player1.rect.y + player1.height < decoration.y - int(renderDistance * 1.2) \
                        or player1.rect.y > decoration.y + decoration.height + int(renderDistance * 1.2) \
                        or player1.rect.x + player1.width < decoration.x - int(renderDistance * 1.2) \
                        or player1.rect.x > decoration.x + decoration.width + int(renderDistance * 1.2):
                    decorations.remove(decoration)
                if player1.rect.y + player1.height > decoration.y - renderDistance \
                        and player1.rect.y < decoration.y + decoration.height + renderDistance \
                        and player1.rect.x + player1.width > decoration.x - renderDistance \
                        and player1.rect.x < decoration.x + decoration.width + renderDistance:
                    decorations.add(decoration)

        # camera adjusted drawing of obstacles and decorations
        x_shift = 960 - (player1.width / 2) - player1.rect.x
        y_shift = 540 - (player1.height / 2) - player1.rect.y
        for obstacle in obstacles:
            screen.blit(obstacle.image, (obstacle.rect.x + x_shift, obstacle.rect.y + y_shift))
        for decoration in decorations:
            screen.blit(decoration.image, (decoration.rect.x + x_shift, decoration.rect.y + y_shift))

        # fps display
        font = pygame.font.Font('font/pixeltype.ttf', 50)
        text = font.render(str(round(clock.get_fps(), 1)), True, (0, 0, 0))
        textRect = text.get_rect()
        screen.blit(text, textRect)

        if frame == 60:
            frame = 0
        else:
            frame += 1
        pgame.display.update()
        clock.tick(60)
    return returnvalue






######################################################
"""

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
    """
