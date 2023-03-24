import pygame.draw

from Entities.Player import Player
from Entities.Enemies import *
import System.pause_Screen
from Entities.Obstacle import Obstacle


class Game:
    def __init__(self, pgame, screen, size_x, size_y, mapId, renderDistance):
        self.pgame = pgame
        self.screen = screen
        self.pgame.display.set_caption('Project A: Secret of the Names')
        self.clock = self.pgame.time.Clock()

        sky = self.pgame.image.load('images/sky.png').convert_alpha()
        self.background = self.pgame.transform.scale(sky, (size_x, size_y))

        ability_border = self.pgame.image.load('images/IngameUI/ability_border.png').convert_alpha()
        self.ability_border = self.pgame.transform.scale(ability_border, (150, 150))

        fireball_spell_icon = self.pgame.image.load('images/IngameUI/fireball_spell_icon.jpg').convert_alpha()
        self.fireball_spell_icon = self.pgame.transform.scale(fireball_spell_icon, (150, 150))

        self.obstacles = self.pgame.sprite.Group()
        self.decorations = self.pgame.sprite.Group()
        self.enemyGroup = self.pgame.sprite.Group()
        enemy_locations = []
        self.renderDistance = renderDistance

        self.projectiles = self.pgame.sprite.Group()
        self.damageHitboxes = self.pgame.sprite.Group()

        self.game_running = True
        self.paused = False
        self.returnvalue = ''
        self.frame = 0
        self.obstacle_list = []
        self.decoration_list = []
        spawn_x = 0
        spawn_y_bottom = 0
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
                            self.obstacle_list.append(
                                Obstacle("grass", (x + 1) * 50 - 50, (y + 1) * 50 - 50, int(amount) * 50, 50))
                        elif Array2D[y][i] == "g":
                            self.decoration_list.append(
                                Obstacle("grass", (x + 1) * 50 - 50, (y + 1) * 50 - 50, int(amount) * 50, 50))

                        elif Array2D[y][i] == "S":
                            self.obstacle_list.append(
                                Obstacle("stone", (x + 1) * 50 - 50, (y + 1) * 50 - 50, int(amount) * 50, 50))
                        elif Array2D[y][i] == "s":
                            self.decoration_list.append(
                                Obstacle("stone", (x + 1) * 50 - 50, (y + 1) * 50 - 50, int(amount) * 50, 50))

                        elif Array2D[y][i] == "D":
                            self.obstacle_list.append(
                                Obstacle("dirt", (x + 1) * 50 - 50, (y + 1) * 50 - 50, int(amount) * 50, 50))
                        elif Array2D[y][i] == "d":
                            self.decoration_list.append(
                                Obstacle("dirt", (x + 1) * 50 - 50, (y + 1) * 50 - 50, int(amount) * 50, 50))

                        Array2D[y] = Array2D[y][:i] + "." + Array2D[y][i + 1:]

                    if Array2D[y][x] == "|":
                        i = y + 1
                        amount = ""
                        while Array2D[i][x].isdigit():
                            amount += Array2D[i][x]
                            i += 1
                        if Array2D[i][x] == "G":
                            self.obstacle_list.append(
                                Obstacle("grass", (x + 1) * 50 - 50, (y + 1) * 50 - 50, 50, int(amount) * 50))
                        Array2D[i] = Array2D[i][:x] + "." + Array2D[i][x + 1:]

                    elif Array2D[y][x] == "P":
                        spawn_x = (x + 1) * 50
                        spawn_y_bottom = (y + 1) * 50

                    elif Array2D[y][x] == "E":
                        enemy_locations.append(((x+1)*50, (y+1)*50))

                    elif Array2D[y][x] == "S":
                        self.obstacle_list.append(Obstacle("stone", (x + 1) * 50 - 50, (y + 1) * 50 - 50, 50, 50))
                    elif Array2D[y][x] == "s":
                        self.decoration_list.append(Obstacle("stone", (x + 1) * 50 - 50, (y + 1) * 50 - 50, 50, 50))

                    elif Array2D[y][x] == "D":
                        self.obstacle_list.append(Obstacle("dirt", (x + 1) * 50 - 50, (y + 1) * 50 - 50, 50, 50))
                    elif Array2D[y][x] == "d":
                        self.decoration_list.append(Obstacle("dirt", (x + 1) * 50 - 50, (y + 1) * 50 - 50, 50, 50))

                    elif Array2D[y][x] == "G":
                        self.obstacle_list.append(Obstacle("grass", (x + 1) * 50 - 50, (y + 1) * 50 - 50, 50, 50))
                    elif Array2D[y][x] == "g":
                        self.decoration_list.append(Obstacle("grass", (x + 1) * 50 - 50, (y + 1) * 50 - 50, 50, 50))

        self.playerGroup = self.pgame.sprite.Group()
        self.player1 = Player(self, 2, spawn_x, spawn_y_bottom)
        self.playerGroup.add(self.player1)

        for enemy in enemy_locations:
            self.enemyGroup.add(HumanLike(self, 1, enemy[0], enemy[1]))

    def run(self):
        while self.game_running:
            for event in self.pgame.event.get():
                if event.type == self.pgame.QUIT:
                    self.pgame.quit()
                    exit()
                keys = self.pgame.key.get_pressed()
                if keys[self.pgame.K_ESCAPE]:
                    self.paused = True
                if keys[self.pgame.K_BACKSPACE]:
                    self.returnvalue = 'game'
                    self.game_running = False
                if keys[self.pgame.K_SPACE]:
                    self.returnvalue = 'postGame'
                    self.game_running = False

            if self.paused:
                next_screen = System.pause_Screen.pause_screen(self.screen, self.pgame)
                if next_screen == 'menu':
                    self.game_running = False
                    self.returnvalue = next_screen
                else:
                    self.paused = not self.paused

            self.screen.blit(self.background, (0, 0))
            self.player1.update()
            self.screen.blit(self.player1.image, (960 - self.player1.width/2, 540 - self.player1.height/2))

            # only render obstacles and decorations within render distance
            # objects not immediately removed once out of render distance
            # each only calculated 4 times a second, not in same frame
            if self.frame % 15 == 0:
                for obstacle in self.obstacle_list:
                    if self.player1.rect.y + self.player1.height < obstacle.y - int(self.renderDistance * 1.2) \
                            or self.player1.rect.y > obstacle.y + obstacle.height + int(self.renderDistance * 1.2) \
                            or self.player1.rect.x + self.player1.width < obstacle.x - int(self.renderDistance * 1.2) \
                            or self.player1.rect.x > obstacle.x + obstacle.width + int(self.renderDistance * 1.2):
                        self.obstacles.remove(obstacle)

                    if self.player1.rect.y + self.player1.height > obstacle.y - self.renderDistance \
                            and self.player1.rect.y < obstacle.y + obstacle.height + self.renderDistance \
                            and self.player1.rect.x + self.player1.width > obstacle.x - self.renderDistance \
                            and self.player1.rect.x < obstacle.x + obstacle.width + self.renderDistance:
                        self.obstacles.add(obstacle)

            elif self.frame % 15 == 1:
                for decoration in self.decoration_list:
                    if self.player1.rect.y + self.player1.height < decoration.y - int(self.renderDistance * 1.2) \
                            or self.player1.rect.y > decoration.y + decoration.height + int(self.renderDistance * 1.2) \
                            or self.player1.rect.x + self.player1.width < decoration.x - int(self.renderDistance * 1.2) \
                            or self.player1.rect.x > decoration.x + decoration.width + int(self.renderDistance * 1.2):
                        self.decorations.remove(decoration)
                    if self.player1.rect.y + self.player1.height > decoration.y - self.renderDistance \
                            and self.player1.rect.y < decoration.y + decoration.height + self.renderDistance \
                            and self.player1.rect.x + self.player1.width > decoration.x - self.renderDistance \
                            and self.player1.rect.x < decoration.x + decoration.width + self.renderDistance:
                        self.decorations.add(decoration)

            # camera adjusted drawing of obstacles and decorations
            x_shift = 960 - (self.player1.width / 2) - self.player1.rect.x
            y_shift = 540 - (self.player1.height / 2) - self.player1.rect.y
            for obstacle in self.obstacles:
                self.screen.blit(obstacle.image, (obstacle.rect.x + x_shift, obstacle.rect.y + y_shift))
            for decoration in self.decorations:
                self.screen.blit(decoration.image, (decoration.rect.x + x_shift, decoration.rect.y + y_shift))
            for enemy in self.enemyGroup:
                enemy.update()
                self.screen.blit(enemy.image, (enemy.rect.x + x_shift, enemy.rect.y + y_shift))
            for projectile in self.projectiles:
                projectile.update()
                self.screen.blit(projectile.image, (projectile.rect.x + x_shift, projectile.rect.y + y_shift))
            for damageBox in self.damageHitboxes:
                damageBox.update()
                self.screen.blit(damageBox.image, (damageBox.rect.x + x_shift, damageBox.rect.y + y_shift))
                x = damageBox.center_pos[0] + x_shift
                y = damageBox.center_pos[1] + y_shift
                pygame.draw.circle(self.screen, (255, 0, 0), (x, y), 4)

            self.draw_ability_icons(self.player1.abilities, 150, 50)

            # fps display
            font = self.pgame.font.Font('font/pixeltype.ttf', 50)
            text = font.render(str(round(self.clock.get_fps(), 1)), True, (0, 0, 0))
            textRect = text.get_rect()
            self.screen.blit(text, textRect)

            if self.frame == 60:
                self.frame = 0
            else:
                self.frame += 1
            self.pgame.display.update()
            self.clock.tick(60)
        return self.returnvalue

    def draw_ability_icons(self, abilities, ui_size, distance):
        max_x = self.screen.get_width()
        x_step = distance+ui_size
        y = self.screen.get_height()-ui_size-(distance/2)

        light_grey = pygame.Surface((ui_size, ui_size), pygame.SRCALPHA)
        light_grey.fill((255, 0, 0, 100))

        self.screen.blit(self.fireball_spell_icon, (max_x - x_step, y))
        if self.player1.abilities[0][2] != 0:
            self.screen.blit(light_grey, (max_x - x_step, y))
            dark_grey = pygame.Surface((ui_size*(abilities[0][2] / abilities[0][1]), ui_size), pygame.SRCALPHA)
            dark_grey.fill((80, 80, 80, 210))
            self.screen.blit(dark_grey, (max_x - x_step, y))

        self.screen.blit(self.ability_border, (max_x - x_step, y))

        self.screen.blit(self.ability_border, (max_x - 2 * x_step, y))
        self.screen.blit(self.ability_border, (max_x - 3 * x_step, y))

