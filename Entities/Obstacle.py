import pygame.sprite
from pygame.locals import *


class Obstacle(pygame.sprite.Sprite):
    def __init__(self, tileset, pos, o_type, LocationInSrc, width, height, scale_factor, flip):
        super().__init__()
        self.x, self.y = pos
        self.x *= scale_factor
        self.y *= scale_factor
        self.height = height
        self.width = width
        self.o_type = o_type

        self.image = pygame.Surface((self.width, self.height), SRCALPHA)
        self.image.blit(tileset, (0,0), (LocationInSrc[0], LocationInSrc[1], width, height))
        if flip == 1:
            self.image = pygame.transform.flip(self.image, True, False)
        elif flip == 2:
            self.image = pygame.transform.flip(self.image, False, True)
        elif flip == 3:
            self.image = pygame.transform.flip(self.image, True, True)
        self.image = pygame.transform.scale_by(self.image, scale_factor)
        self.width *= scale_factor
        self.height *= scale_factor


        self.rect = Rect(self.x, self.y, self.width, self.height)
