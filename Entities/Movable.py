import pygame
import json
from .Enums import Motion
from pygame.locals import *


class Movable(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        super().__init__()
        self.game = game
        self.x = x
        self.y = y
        self.rect = Rect(0, 0, 0, 0)
        self.width = 0
        self.height = 0
        self.animation = Motion.IDLE
        self.last_animation = Motion.IDLE
        self.motion_index = 0
        self.airbound = False
        self.on_left_wall = False
        self.on_right_wall = False
        self.last_direction_right = True
        self.gravity = 0
        self.speed = 0
        self.obstacles = game.obstacles

    def move(self):
        self.rect.x += self.speed
        if abs(self.speed) > self.agility:
            self.on_left_wall = False
            self.on_right_wall = False
        if self.speed > 0:
            self.on_left_wall = False
        elif self.speed < 0:
            self.on_right_wall = False

    def apply_gravity(self):
        # prevent jump ability when dropped from obstacle
        if self.gravity != 0:
            self.airbound = True
        self.gravity += 1
        self.rect.y += self.gravity

    def reset_motion_index(self):
        if self.animation != self.last_animation:
            self.motion_index = 0

    def take_damage(self, amount):
        if amount >= self.hp:
            self.hp = 0
        else:
            self.hp -= amount

    def drawing(self, img):
        self.image.fill((0, 0, 0, 0))
        self.image.blit(img, (0, 0))
        # self.mask = pygame.mask.from_surface(self.image)
        pygame.draw.rect(self.image, (255, 0, 0),
                         Rect(0, 0, self.width, self.height), 5)
        pygame.draw.rect(self.image, (180, 180, 180),
                         Rect(0, 5, self.width, 10))
        pygame.draw.rect(self.image, (255 - 255 * self.hp / self.max_hp, 255 * self.hp / self.max_hp, 0),
                         Rect(0, 5, self.width * self.hp / self.max_hp,
                              10))

    # determine any collision, adapt movement accordingly
    def collision_detection(self):
        on_wall = self.on_left_wall or self.on_right_wall
        colliders = pygame.sprite.spritecollide(self, self.obstacles, False)
        if len(colliders) > 0:
            horizontal_right = False
            horizontal_boundary = None

            vertical_boundary = None
            vertically_down = False

            self.rect.x -= self.speed
            for col in colliders:
                # check if horizontally collided
                if not pygame.sprite.collide_rect(self, col):
                    # check if collided from left, moving right
                    if self.rect.x < col.x:
                        horizontal_right = True
                        if horizontal_boundary is None or horizontal_boundary > col.x:
                            horizontal_boundary = col.x
                    else:
                        horizontal_right = False
                        if horizontal_boundary is None or horizontal_boundary < (col.x + col.width):
                            horizontal_boundary = col.x + col.width

            self.rect.x += self.speed
            self.rect.y -= self.gravity
            for col in colliders:
                # check if vertically collided
                if not pygame.sprite.collide_rect(self, col):
                    # check if collided from above, falling on top
                    if self.rect.y < col.y:
                        vertically_down = True
                        if vertical_boundary is None or vertical_boundary > col.y:
                            vertical_boundary = col.y
                    else:
                        if vertical_boundary is None or vertical_boundary < (col.y + col.height):
                            vertical_boundary = col.y + col.height
            self.rect.y += self.gravity

            #############################################

            # only on wall, not on ground OR neither
            if (on_wall and self.airbound) or (not on_wall and self.airbound):
                # rebound horizontally
                if horizontal_boundary is not None:
                    self.speed = 0
                    if horizontal_right:
                        self.on_right_wall = True
                        self.rect.x = horizontal_boundary - self.width
                    else:
                        self.on_left_wall = True
                        self.rect.x = horizontal_boundary
                # if any collision still exists
                if pygame.sprite.spritecollide(self, self.obstacles, False):
                    # rebound vertically aswell
                    if vertical_boundary is not None:
                        self.gravity = 0
                        if vertically_down:
                            self.airbound = False
                            self.rect.y = vertical_boundary - self.height
                        else:
                            self.rect.y = vertical_boundary

            # only on ground, not on wall
            elif not on_wall and not self.airbound:
                # rebound vertically
                if vertical_boundary is not None:
                    self.gravity = 0
                    if vertically_down:
                        self.airbound = False
                        self.rect.y = vertical_boundary - self.height
                    else:
                        self.rect.y = vertical_boundary
                # if any collision still exists
                if pygame.sprite.spritecollide(self, self.obstacles, False):
                    # rebound horizontally aswell
                    if horizontal_boundary is not None:
                        self.speed = 0
                        if horizontal_right:
                            self.on_right_wall = True
                            self.rect.x = horizontal_boundary - self.width
                        else:
                            self.on_left_wall = True
                            self.rect.x = horizontal_boundary

            # both on wall, and on ground
            if on_wall and not self.airbound:
                # rebound vertically
                if vertical_boundary is not None:
                    self.gravity = 0
                    if vertically_down:
                        self.airbound = False
                        self.rect.y = vertical_boundary - self.height
                    else:
                        self.rect.y = vertical_boundary

                # rebound horizontally aswell
                if horizontal_boundary is not None:
                    self.speed = 0
                    if horizontal_right:
                        self.on_right_wall = True
                        self.rect.x = horizontal_boundary - self.width
                    else:
                        self.on_left_wall = True
                        self.rect.x = horizontal_boundary
