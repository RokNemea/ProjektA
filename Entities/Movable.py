import pygame
import json
from .Enums import Motion
from pygame.locals import *


class Movable(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        super().__init__()
        self.game = game
        self.image = game.screen
        self.rect = Rect(0, 0, 0, 0)
        self.width = 0
        self.height = 0
        self.animation = Motion.IDLE
        self.last_animation = Motion.IDLE
        self.motion_index = 0
        self.airbound = False
        self.last_direction_right = True
        self.gravity = 0
        self.speed = 0
        self.obstacles = game.obstacles

    def move(self):
        self.rect.x += self.speed

    def apply_gravity(self):
        self.gravity += 1
        self.rect.y += self.gravity

    def reset_motion_index(self):
        if self.animation != self.last_animation:
            self.motion_index = 0

    # determine any collision, adapt movement accordingly
    def collision_detection2(self):
        colliders = pygame.sprite.spritecollide(self, self.obstacles, False)
        if len(colliders) > 0:
            for col in colliders:
                # check if they still collide after each correction
                if pygame.sprite.collide_rect(self, col):
                    # determine collision-depth in y-direction
                    if self.rect.y + self.height > col.y:
                        delta_y = self.rect.y + self.height - col.y
                    elif col.y + col.height > self.rect.y:
                        delta_y = col.y + col.height - self.rect.y
                    else:
                        delta_y = 0
                        print("wrong collision detection! y")

                    # determine collision-depth in x-direction
                    if self.rect.x + self.width > col.x:
                        delta_x = self.rect.x + self.width - col.x
                    elif col.x + col.width > self.rect.x:
                        delta_x = col.x + col.width - self.rect.x
                    else:
                        delta_x = 0
                        print("wrong collision detection! x")

                    if abs(delta_y) <= abs(delta_x):
                        # collided rather vertically
                        if self.gravity > 0:
                            self.gravity = 0
                        # check if collided from above
                        if self.rect.y - self.gravity < col.y:
                            self.airbound = False
                            self.rect.y = col.y - self.height
                        else:
                            self.rect.y = col.y + col.height

                    else:
                        # collided rather horizontally
                        self.speed = 0
                        # check if collided from the right side
                        if self.rect.x - self.speed > col.x:
                            self.rect.x = col.x + col.width
                        else:
                            self.rect.x = col.x - self.width

    # determine any collision, adapt movement accordingly, ursprünglich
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





