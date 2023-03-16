import pygame.sprite
from pygame.locals import *


class Obstacle(pygame.sprite.Sprite):
    def __init__(self, otype, x, y, width, height):
        super().__init__()

        self.collidable = True
        self.x = x
        self.y = y
        self.height = height
        self.width = width
        self.image = pygame.Surface((self.width, self.height))
        self.img = pygame.image.load(f'images/Textures/{otype}.png').convert_alpha()

        if self.width > self.height:
            self.img = pygame.transform.scale(self.img, (self.height, self.height))
            for i_x in range(0, self.width, self.height):
                self.image.blit(self.img, (i_x, 0))
        elif self.width < self.height:
            self.img = pygame.transform.scale(self.img, (self.width, self.width))
            for i_y in range(0, self.height, self.width):
                self.image.blit(self.img, (0, i_y))
        else:
            self.img = pygame.transform.scale(self.img, (self.width, self.height))
            self.image.blit(self.img, (0, 0))

        self.rect = Rect(self.x, self.y, self.width, self.height)
        # self.mask = pygame.mask.from_surface(self.image)
