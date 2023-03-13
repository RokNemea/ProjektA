import pygame.sprite
from .Enums import Motion
from pygame.locals import *


class Player(pygame.sprite.Sprite):
    def __init__(self, number, obstacles):
        super().__init__()

        self.obstacles = obstacles
        self.gravity = 0
        self.speed = 0
        self.speedMAX = 20
        self.agility = 1
        self.motion = Motion.IDLE
        self.motion_index = 0
        self.height = 128
        self.width = 128
        self.jump_force = -30
        self.airbound = False
        self.last_direction_right = True
        self.can_move_airbound = True
        self.hpMax = 100
        self.hp = self.hpMax

        player_walk1 = pygame.image.load(f'images/Character{number}/walk1.png').convert_alpha()
        player_walk1 = pygame.transform.scale(player_walk1, (self.width, self.height))
        player_walk2 = pygame.image.load(f'images/Character{number}/walk2.png').convert_alpha()
        player_walk2 = pygame.transform.scale(player_walk2, (self.width, self.height))
        player_walk3 = pygame.image.load(f'images/Character{number}/walk3.png').convert_alpha()
        player_walk3 = pygame.transform.scale(player_walk3, (self.width, self.height))
        player_walk4 = pygame.image.load(f'images/Character{number}/walk4.png').convert_alpha()
        player_walk4 = pygame.transform.scale(player_walk4, (self.width, self.height))
        self.player_walk = [player_walk1, player_walk2, player_walk3, player_walk4]

        player_jump1 = pygame.image.load(f'images/Character{number}/jump1.png').convert_alpha()
        player_jump1 = pygame.transform.scale(player_jump1, (self.width, self.height))
        player_jump2 = pygame.image.load(f'images/Character{number}/jump2.png').convert_alpha()
        player_jump2 = pygame.transform.scale(player_jump2, (self.width, self.height))
        player_jump3 = pygame.image.load(f'images/Character{number}/jump3.png').convert_alpha()
        player_jump3 = pygame.transform.scale(player_jump3, (self.width, self.height))
        player_jump4 = pygame.image.load(f'images/Character{number}/jump4.png').convert_alpha()
        player_jump4 = pygame.transform.scale(player_jump4, (self.width, self.height))
        self.player_jump = [player_jump1, player_jump2, player_jump3, player_jump4]

        player_hit1 = pygame.image.load(f'images/Character{number}/hit1.png').convert_alpha()
        player_hit1 = pygame.transform.scale(player_hit1, (self.width, self.height))
        player_hit2 = pygame.image.load(f'images/Character{number}/hit2.png').convert_alpha()
        player_hit2 = pygame.transform.scale(player_hit2, (self.width, self.height))
        player_hit3 = pygame.image.load(f'images/Character{number}/hit3.png').convert_alpha()
        player_hit3 = pygame.transform.scale(player_hit3, (self.width, self.height))
        self.player_hit = [player_hit1, player_hit2, player_hit3]

        player_run1 = pygame.image.load(f'images/Character{number}/run1.png').convert_alpha()
        player_run1 = pygame.transform.scale(player_run1, (self.width, self.height))
        player_run2 = pygame.image.load(f'images/Character{number}/run2.png').convert_alpha()
        player_run2 = pygame.transform.scale(player_run2, (self.width, self.height))
        player_run3 = pygame.image.load(f'images/Character{number}/run3.png').convert_alpha()
        player_run3 = pygame.transform.scale(player_run3, (self.width, self.height))
        player_run4 = pygame.image.load(f'images/Character{number}/run3.png').convert_alpha()
        player_run4 = pygame.transform.scale(player_run4, (self.width, self.height))
        self.player_run = [player_run1, player_run2, player_run3, player_run4]

        player_slash1 = pygame.image.load(f'images/Character{number}/slash1.png').convert_alpha()
        player_slash1 = pygame.transform.scale(player_slash1, (self.width, self.height))
        player_slash2 = pygame.image.load(f'images/Character{number}/slash2.png').convert_alpha()
        player_slash2 = pygame.transform.scale(player_slash2, (self.width, self.height))
        player_slash3 = pygame.image.load(f'images/Character{number}/slash3.png').convert_alpha()
        player_slash3 = pygame.transform.scale(player_slash3, (self.width, self.height))
        player_slash4 = pygame.image.load(f'images/Character{number}/slash3.png').convert_alpha()
        player_slash4 = pygame.transform.scale(player_slash4, (self.width, self.height))
        self.player_slash = [player_slash1, player_slash2, player_slash3, player_slash4]

        player_climb1 = pygame.image.load(f'images/Character{number}/climb1.png').convert_alpha()
        player_climb1 = pygame.transform.scale(player_climb1, (self.width, self.height))
        player_climb2 = pygame.image.load(f'images/Character{number}/climb2.png').convert_alpha()
        player_climb2 = pygame.transform.scale(player_climb2, (self.width, self.height))
        player_climb3 = pygame.image.load(f'images/Character{number}/climb3.png').convert_alpha()
        player_climb3 = pygame.transform.scale(player_climb3, (self.width, self.height))
        player_climb4 = pygame.image.load(f'images/Character{number}/climb3.png').convert_alpha()
        player_climb4 = pygame.transform.scale(player_climb4, (self.width, self.height))
        self.player_climb = [player_climb1, player_climb2, player_climb3, player_climb4]

        self.image = pygame.display.set_mode((self.width, self.height))
        self.rect = self.image.get_rect(topleft=(0, 0))
        self.change_image(self.player_walk[0])

    # draws current frame on the image property, which will be drawn on the screen in the main function
    def change_image(self, img):
        self.image.blit(img, (960 - (self.width / 2), 540 - (self.height / 2)))
        pygame.draw.rect(self.image, (255, 0, 0),
                         Rect(960 - (self.width / 2), 540 - (self.height / 2), self.width, self.height), 5)
        pygame.draw.rect(self.image, (180, 180, 180),
                         Rect(960 - (self.width / 2), 540 - (self.height / 2) + 5, self.width, 10))
        pygame.draw.rect(self.image, (255 - 255 * self.hp / self.hpMax, 255 * self.hp / self.hpMax, 0),
                         Rect(960 - (self.width / 2), 540 - (self.height / 2) + 5, self.width * self.hp / self.hpMax,
                              10))

    #
    def player_input(self):
        keys = pygame.key.get_pressed()

        # airbound if no direction change while airbound allowed
        if not (keys[pygame.K_a] and keys[pygame.K_d]) and (not self.airbound or self.can_move_airbound):
            # accelerate right
            if keys[pygame.K_d]:
                if self.hp > 0:
                    self.hp -= 1
                self.speed += self.agility
                if self.speed > self.speedMAX:
                    self.speed = self.speedMAX
            # accelerate left
            if keys[pygame.K_a]:
                self.speed -= self.agility
                if self.speed < -self.speedMAX:
                    self.speed = -self.speedMAX

        # jump
        if keys[pygame.K_w] and not self.airbound:
            self.gravity = self.jump_force
            self.airbound = True

        # airbound if no direction change while airbound allowed
        if not keys[pygame.K_d] and not keys[pygame.K_a] and (not self.airbound or self.can_move_airbound):
            if abs(self.speed) <= self.agility:
                self.speed = 0
            else:
                if self.speed < 0:
                    self.speed += self.agility
                elif self.speed > 0:
                    self.speed -= self.agility

        self.collision_detection()
        # prevent jump ability when dropped from obstacle
        if self.gravity != 0:
            self.airbound = True

        # determine movement for animation, update last Direction
        if self.airbound:
            if self.speed > 0 or (self.speed == 0 and self.last_direction_right):
                self.motion = Motion.JUMP_RIGHT
                self.last_direction_right = True
            else:
                self.motion = Motion.JUMP_LEFT
                self.last_direction_right = False
        else:
            if self.speed > 0:
                self.motion = Motion.WALK_RIGHT
                self.last_direction_right = True
            elif self.speed < 0:
                self.motion = Motion.WALK_LEFT
                self.last_direction_right = False
            else:
                self.motion = Motion.IDLE

    def move(self):
        self.rect.x += self.speed

    def apply_gravity(self):
        self.gravity += 1
        self.rect.y += self.gravity

    # determine any collision, adapt movement accordingly
    def collision_detection(self):
        colliders = pygame.sprite.spritecollide(self, self.obstacles, False)
        if len(colliders) > 0:
            self.rect.x -= self.speed
            horizontally = False
            vertically = False
            horizontal_colliders = []
            for col in colliders:
                # check if horizontally collided
                if not pygame.sprite.collide_rect(self, col):
                    horizontally = True
                    horizontal_colliders.append(col)
                    self.speed = 0
                    if self.rect.x < col.x:
                        self.rect.x = col.x - self.width
                    else:
                        self.rect.x = col.x + col.width
            if not horizontally:
                self.rect.x += self.speed

            self.rect.y -= self.gravity
            for col in colliders:
                if not pygame.sprite.collide_rect(self, col) and col not in horizontal_colliders:
                    vertically = True
                    self.gravity = 0
                    if self.rect.y < col.y:
                        self.airbound = False
                        self.rect.y = col.y - self.height
                    else:
                        self.rect.y = col.y + col.height
            if not vertically:
                self.rect.y += self.gravity

    # choose correct image depending on motion and frame
    def animate(self):
        if self.motion == Motion.IDLE:
            if self.last_direction_right:
                self.change_image(self.player_walk[0])
            else:
                self.change_image(pygame.transform.flip(self.player_walk[0], True, False))
        elif self.motion == Motion.JUMP_RIGHT:
            self.motion_index += 0.1
            self.change_image(self.player_jump[int(self.motion_index)])
            if self.motion_index >= 3:
                self.motion_index = 0
        elif self.motion == Motion.JUMP_LEFT:
            self.motion_index += 0.1
            self.change_image(pygame.transform.flip(self.player_jump[int(self.motion_index)], True, False))
            if self.motion_index >= 3:
                self.motion_index = 0
        elif self.motion == Motion.WALK_RIGHT:
            self.motion_index += 0.1
            self.change_image(self.player_walk[int(self.motion_index)])
            if self.motion_index >= 3:
                self.motion_index = 0
        elif self.motion == Motion.WALK_LEFT:
            self.motion_index += 0.1
            self.change_image(pygame.transform.flip(self.player_walk[int(self.motion_index)], True, False))
            if self.motion_index >= 3:
                self.motion_index = 0

    def set_position(self, x, y):
        self.rect.x = x
        self.rect.y = y

    def update(self):
        self.player_input()
        self.animate()
        self.apply_gravity()
        self.move()