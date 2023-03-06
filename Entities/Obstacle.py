import pygame.sprite


class Obstacle(pygame.sprite.Sprite):
    def __init__(self, otype, x, y, width, height):
        super().__init__()

        self.collidable = True
        self.x = x
        self.y = y
        self.height = height
        self.width = width
        self.image = pygame.image.load(f'images/Textures/{otype}.png').convert_alpha()
        self.image = pygame.transform.scale(self.image, (self.width, self.height))
        self.rect = self.image.get_rect(topleft=(self.x, self.y))
