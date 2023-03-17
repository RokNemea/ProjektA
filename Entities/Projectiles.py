import pygame
import json
import math
from pygame.locals import *


class Projectile(pygame.sprite.Sprite):
    def __init__(self, game, number, x, y, vector):
        super().__init__()
        self.game = game
        self.number = number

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

        d = math.sqrt(vector[0]**2 + vector[1]**2)
        self.vector = []
        self.vector[0] = int(vector[0] / d * self.speed)
        self.vector[1] = int(vector[1] / d * self.speed)

        self.image = pygame.Surface([self.width, self.height], pygame.SRCALPHA, 32)
        self.image = self.image.convert_alpha()
        self.rect = Rect(x, y, self.width, self.height)


