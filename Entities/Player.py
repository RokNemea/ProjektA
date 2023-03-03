import pygame.sprite
import pygame.sprite


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        player_walk1 = pygame.image.load('images/Character/tile023.png').convert_alpha()
        player_walk1 = pygame.transform.scale(player_walk1, (128, 128))
        player_walk2 = pygame.image.load('images/Character/tile024.png').convert_alpha()
        player_walk2 = pygame.transform.scale(player_walk2, (128, 128))
        player_walk3 = pygame.image.load('images/Character/tile025.png').convert_alpha()
        player_walk3 = pygame.transform.scale(player_walk3, (128, 128))
        player_walk4 = pygame.image.load('images/Character/tile026.png').convert_alpha()
        player_walk4 = pygame.transform.scale(player_walk4, (128, 128))
        self.player_walk = [player_walk1, player_walk2, player_walk3, player_walk4]

        player_jump1 = pygame.image.load('images/Character/tile027.png').convert_alpha()
        player_jump1 = pygame.transform.scale(player_jump1, (128, 128))
        player_jump2 = pygame.image.load('images/Character/tile028.png').convert_alpha()
        player_jump2 = pygame.transform.scale(player_jump2, (128, 128))
        player_jump3 = pygame.image.load('images/Character/tile029.png').convert_alpha()
        player_jump3 = pygame.transform.scale(player_jump3, (128, 128))
        player_jump4 = pygame.image.load('images/Character/tile030.png').convert_alpha()
        player_jump4 = pygame.transform.scale(player_jump4, (128, 128))
        self.player_jump = [player_jump1, player_jump2, player_jump3, player_jump4]

        self.image = player_walk1


        self.rect = self.image.get_rect(midbottom = (800,800))
        self.gravity = 0

    def player_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w] and self.rect.bottom >= 850:
            self.gravity = -20

    def apply_gravity(self):
        self.gravity += 1
        self.rect.y += self.gravity
        if self.rect.bottom >= 850:
            self.rect.bottom = 850

    def update(self):
        self.player_input()
        self.apply_gravity()
