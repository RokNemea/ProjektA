import enum
import pygame.sprite
from .Enums import Enemies


class Enemy(pygame.sprite.Sprite):
    def __init__(self, kind, x, y):
        super().__init__()

        self.type = Enemies(kind)

        self.width = 0
        self.height = 0
        self.x = x
        self.y = y

        self.image = pygame.display.set_mode((self.width, self.height))
        self.rect = self.image.get_rect(topleft=(self.x, self.y))



