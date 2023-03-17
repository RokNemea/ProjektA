import pygame
import json
import math
from pygame.locals import *


class Projectile(pygame.sprite.Sprite):
    def __init__(self, game, number, x, y, vector):
        super().__init__()
        self.game = game
        self.number = number
        self.obstacles = game.obstacles
        self.targets = game.enemyGroup
        #self.targets.add(game.player1)

        with open("Entities/projectile_specs/projectiles.json") as file:
            data = json.load(file)

        for p in data:
            if p.get("number") == self.number:
                self.speed = p.get("speed")
                self.width = p.get("width")
                self.height = p.get("height")
                self.direct_damage = p.get("direct_damage")
                self.indirect_damage = p.get("indirect_damage")
                self.radius = p.get("radius")

        d = math.sqrt((vector[0] ** 2) + (vector[1] ** 2))
        self.vector = vector
        self.vector[0] = int(vector[0] / d * self.speed)
        self.vector[1] = int(vector[1] / d * self.speed)

        self.image = pygame.Surface([self.width, self.height], pygame.SRCALPHA, 32)
        self.image = self.image.convert_alpha()
        self.rect = Rect(x, y, self.width, self.height)

        player_walk1 = pygame.image.load(f'images/Character{number}/walk1.png').convert_alpha()
        self.player_walk1 = pygame.transform.scale(player_walk1, (self.width, self.height))

    def animate(self):
        self.image.fill("Red")

    def move(self):
        self.rect.x += self.vector[0]
        self.rect.y += self.vector[1]

    def detect_collision(self, group, deadly):
        print("checked_collision")
        colliders = pygame.sprite.spritecollide(self, group, False)
        if len(colliders) > 0:
            if deadly:
                for col in colliders:
                    if col.hp <= self.direct_damage:
                        col.hp = 0
                    else:
                        col.hp -= self.direct_damage
            #del self

    def update(self):
        self.move()
        self.detect_collision(self.targets, True)
        self.detect_collision(self.obstacles, False)
        self.animate()
