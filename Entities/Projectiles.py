import pygame
import json
import math
from pygame.locals import *


class Projectile(pygame.sprite.Sprite):
    def __init__(self, game, parent, shot_by_player, number, x, y, vector):
        super().__init__()
        self.game = game
        self.parent = parent
        self.number = number
        self.obstacles = game.obstacles
        self.start = [x, y]
        self.frame = 0

        # load properties
        with open("Entities/projectile_specs/Projectiles.json") as file:
            data = json.load(file)

        for p in data:
            if p.get("number") == self.number:
                self.speed = p.get("speed")
                self.width = p.get("width")
                self.height = p.get("height")
                self.direct_damage = p.get("direct_damage")
                self.indirect_damage = p.get("indirect_damage")
                self.radius = p.get("radius")
                self.range = p.get("range")
                self.collateral = p.get("collateral")
                self.friendly_fire = p.get("friendly_fire")

        if shot_by_player:
            self.targets = self.game.enemyGroup
            if self.friendly_fire:
                for player in self.game.playerGroup:
                    self.targets.add(player)
        else:
            self.targets = self.game.playerGroup
            if self.friendly_fire:
                for enemy in self.game.enemyGroup:
                    self.targets.add(enemy)

        self.already_hit = set([])

        d = math.dist([0, 0], vector)
        self.vector = vector
        self.vector[0] = int(vector[0] / d * self.speed)
        self.vector[1] = int(vector[1] / d * self.speed)

        fly1 = pygame.image.load(f"images/Projectiles/Projectile{self.number}/fly1.png").convert_alpha()
        fly1 = pygame.transform.scale(fly1, (self.width, self.height))
        fly2 = pygame.image.load(f"images/Projectiles/Projectile{self.number}/fly2.png").convert_alpha()
        fly2 = pygame.transform.scale(fly2, (self.width, self.height))
        fly3 = pygame.image.load(f"images/Projectiles/Projectile{self.number}/fly3.png").convert_alpha()
        fly3 = pygame.transform.scale(fly3, (self.width, self.height))
        fly4 = pygame.image.load(f"images/Projectiles/Projectile{self.number}/fly4.png").convert_alpha()
        fly4 = pygame.transform.scale(fly4, (self.width, self.height))
        self.flying = [fly1, fly2, fly3, fly4]

        self.image = pygame.Surface([self.width, self.height], pygame.SRCALPHA, 32)
        self.image = self.image.convert_alpha()
        self.rect = Rect(x-(self.width/2), y-(self.height/2), self.width, self.height)

    def animate(self):
        self.image.fill((0,0,0,0))
        self.frame += 0.2
        if self.frame >= 3:
            self.frame = 0
        if self.vector[0] > 0:
            self.image.blit(self.flying[int(self.frame)], (0, 0))
        else:
            self.image.blit(pygame.transform.flip(self.flying[int(self.frame)], True, False), (0, 0))

    def move(self):
        self.rect.x += self.vector[0]
        self.rect.y += self.vector[1]

    def check_range(self):
        if math.dist(self.start, (self.rect.x, self.rect.y)) > self.range:
            self.kill()

    def detect_collision(self, group, deadly):
        colliders = pygame.sprite.spritecollide(self, group, False)
        if len(colliders) > 0:
            if deadly:
                for col in colliders:
                    if col is not self.parent and col not in self.already_hit:
                        self.already_hit.add(col)
                        if col.hp <= self.direct_damage:
                            col.hp = 0
                        else:
                            col.hp -= self.direct_damage
            self.kill()

    def update(self):
        print(self.rect.x)
        self.check_range()
        self.move()
        self.detect_collision(self.targets, True)
        self.detect_collision(self.obstacles, False)
        self.animate()
