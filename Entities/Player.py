import pygame.sprite
import pygame.sprite
from .Enums import Motion

class Player(pygame.sprite.Sprite):
    def __init__(self, number):
        super().__init__()


        player_walk1 = pygame.image.load(f'images/Character{number}/walk1.png').convert_alpha()
        player_walk1 = pygame.transform.scale(player_walk1, (128, 128))
        player_walk2 = pygame.image.load(f'images/Character{number}/walk2.png').convert_alpha()
        player_walk2 = pygame.transform.scale(player_walk2, (128, 128))
        player_walk3 = pygame.image.load(f'images/Character{number}/walk3.png').convert_alpha()
        player_walk3 = pygame.transform.scale(player_walk3, (128, 128))
        player_walk4 = pygame.image.load(f'images/Character{number}/walk4.png').convert_alpha()
        player_walk4 = pygame.transform.scale(player_walk4, (128, 128))
        self.player_walk = [player_walk1, player_walk2, player_walk3, player_walk4]

        player_jump1 = pygame.image.load(f'images/Character{number}/jump1.png').convert_alpha()
        player_jump1 = pygame.transform.scale(player_jump1, (128, 128))
        player_jump2 = pygame.image.load(f'images/Character{number}/jump2.png').convert_alpha()
        player_jump2 = pygame.transform.scale(player_jump2, (128, 128))
        player_jump3 = pygame.image.load(f'images/Character{number}/jump3.png').convert_alpha()
        player_jump3 = pygame.transform.scale(player_jump3, (128, 128))
        player_jump4 = pygame.image.load(f'images/Character{number}/jump4.png').convert_alpha()
        player_jump4 = pygame.transform.scale(player_jump4, (128, 128))
        self.player_jump = [player_jump1, player_jump2, player_jump3, player_jump4]

        player_hit1 = pygame.image.load('images/Character/tile031.png').convert_alpha()
        player_hit1 = pygame.transform.scale(player_hit1, (128, 128))
        player_hit2 = pygame.image.load('images/Character/tile032.png').convert_alpha()
        player_hit2 = pygame.transform.scale(player_hit2, (128, 128))
        self.player_hit = [player_hit1, player_hit2]

        player_run1 = pygame.image.load('images/Character/tile037.png').convert_alpha()
        player_run1 = pygame.transform.scale(player_run1, (128, 128))
        player_run2 = pygame.image.load('images/Character/tile038.png').convert_alpha()
        player_run2 = pygame.transform.scale(player_run2, (128, 128))
        player_run3 = pygame.image.load('images/Character/tile039.png').convert_alpha()
        player_run3 = pygame.transform.scale(player_run3, (128, 128))
        player_run4 = pygame.image.load('images/Character/tile040.png').convert_alpha()
        player_run4 = pygame.transform.scale(player_run4, (128, 128))
        self.player_run = [player_run1, player_run2, player_run3, player_run4]

        self.image = player_walk1
        self.rect = self.image.get_rect(midbottom=(800, 800))
        self.gravity = 0
        self.speed = 0
        self.speedMAX = 10
        self.momentum = 0
        self.motion = Motion.IDLE
        self.motion_index = 0

    def player_input(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w] and self.rect.bottom >= 850:
            if self.speed >= 0:
                self.motion = Motion.JUMP_RIGHT
                self.motion_index = 0
            else:
                self.motion = Motion.JUMP_LEFT
                self.motion_index = 0
            self.gravity = -20

        if keys[pygame.K_d]:
            if self.motion == Motion.JUMP_LEFT:
                self.motion = Motion.JUMP_RIGHT
                self.motion_index = 0
            elif self.motion == Motion.WALK_LEFT or self.motion == Motion.IDLE:
                self.motion = Motion.WALK_RIGHT
                self.motion_index = 0
            if self.speed < self.speedMAX:
                self.speed += 10

        if keys[pygame.K_a]:
            if self.motion == Motion.JUMP_RIGHT:
                self.motion = Motion.JUMP_LEFT
                self.motion_index = 0
            elif self.motion == Motion.WALK_RIGHT or self.motion == Motion.IDLE:
                self.motion = Motion.WALK_LEFT
                self.motion_index = 0
            if self.speed > -self.speedMAX:
                self.speed -= 10

    def move(self):
        self.rect.x += self.speed
        self.speed = 0

    def apply_gravity(self):
        self.gravity += 1
        self.rect.y += self.gravity
        if self.rect.bottom >= 850:
            self.rect.bottom = 850
            self.motion = Motion.IDLE


    def animate(self):
        if self.motion == Motion.JUMP_RIGHT:
            self.motion_index += 0.1
            self.image = self.player_jump[int(self.motion_index)]
            if self.motion_index >= 3:
                self.motion_index = 0
        elif self.motion == Motion.JUMP_LEFT:
            self.motion_index += 0.1
            self.image = pygame.transform.flip(self.player_jump[int(self.motion_index)], True, False)
            if self.motion_index >= 3:
                self.motion_index = 0
        elif self.motion == Motion.WALK_RIGHT:
            self.motion_index += 0.1
            self.image = self.player_walk[int(self.motion_index)]
            if self.motion_index >= 3:
                self.motion_index = 0
        elif self.motion == Motion.WALK_LEFT:
            self.motion_index += 0.1
            self.image = pygame.transform.flip(self.player_walk[int(self.motion_index)], True, False)
            if self.motion_index >= 3:
                self.motion_index = 0



    def update(self):
        self.player_input()
        self.animate()
        print(self.motion)
        self.apply_gravity()
        self.move()
