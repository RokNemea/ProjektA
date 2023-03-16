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
        self.on_wall = False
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
    def collision_detection(self):
        colliders = pygame.sprite.spritecollide(self, self.obstacles, False)
        if len(colliders) > 0:
            horizontal_right = False
            horizontal_boundary = None
            furthest_horizontal_col = None

            vertical_boundary = None
            vertically_down = False
            furthest_vertical_col = None

            self.rect.x -= self.speed
            for col in colliders:
                # check if horizontally collided
                if not pygame.sprite.collide_rect(self, col):
                    # check if collided from left, moving right
                    if self.rect.x < col.x:
                        horizontal_right = True
                        if horizontal_boundary is None or horizontal_boundary > col.x:
                            furthest_horizontal_col = col
                            horizontal_boundary = col.x
                    else:
                        horizontal_right = False
                        if horizontal_boundary is None or horizontal_boundary < (col.x + col.width):
                            furthest_horizontal_col = col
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
                            furthest_vertical_col = col
                            vertical_boundary = col.y
                    else:
                        if vertical_boundary is None or vertical_boundary < (col.y + col.height):
                            furthest_vertical_col = col
                            vertical_boundary = col.y + col.height
            self.rect.y += self.gravity

            #if horizontal_boundary is None and vertical_boundary is None:
             #   print("Apokalypse")

            #############################################

            # only on wall, not on ground OR neither
            if (self.on_wall and self.airbound) or (not self.on_wall and self.airbound):
                # rebound horizontally
                if horizontal_boundary is not None:
                    self.speed = 0
                    self.on_wall = True
                    if horizontal_right:
                        self.rect.x = horizontal_boundary - self.width
                    else:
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
            elif not self.on_wall and not self.airbound:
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
                        self.on_wall = True
                        if horizontal_right:
                            self.rect.x = horizontal_boundary - self.width
                        else:
                            self.rect.x = horizontal_boundary

            # both on wall, and on ground
            if self.on_wall and not self.airbound:
                print("both")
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
                    self.on_wall = True
                    if horizontal_right:
                        self.rect.x = horizontal_boundary - self.width
                    else:
                        self.rect.x = horizontal_boundary





    # determine any collision, adapt movement accordingly, ursprünglich
    def collision_detection2(self):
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





