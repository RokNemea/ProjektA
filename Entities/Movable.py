import pygame
from pygame.locals import *

import projectA.Entities.Enums as Enums


class Movable(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        super().__init__()
        self.game = game
        self.x = x
        self.y = y
        self.rect = Rect(0, 0, 0, 0)
        self.width = 0
        self.height = 0
        self.animation = Enums.Motion.IDLE
        self.last_animation = Enums.Motion.IDLE
        self.motion_index = 0
        self.airbound = False
        self.on_left_wall = False
        self.on_right_wall = False
        self.last_direction_right = True
        self.gravity = 0
        self.speed = 0
        self.obstacles = game.obstacles
        self.accelerating = False
        self.in_lava = False
        self.in_water = False
        self.on_ladder = False
        self.climbed = False


    ############################ACTIONS############################

    def move_right(self):
        if self.in_lava:
            v_max = self.max_speed_lava
            acc = self.agility_lava
        elif self.in_water:
            v_max = self.max_speed_water
            acc = self.agility_water
        elif self.on_ladder:
            v_max = 2
            acc = 1
        else:
            v_max = self.max_speed
            acc = self.agility

        if abs(self.speed) <= abs(v_max) and (self.can_move_airbound or not self.airbound):
            if self.can_move_airbound or not self.airbound:
                self.speed += acc
                if self.speed > v_max:
                    self.speed = v_max
            self.accelerating = True

    def move_left(self):
        if self.in_lava:
            v_max = self.max_speed_lava
            acc = self.agility_lava
        elif self.in_water:
            v_max = self.max_speed_water
            acc = self.agility_water
        elif self.on_ladder:
            v_max = 2
            acc = 1
        else:
            v_max = self.max_speed
            acc = self.agility

        if abs(self.speed) <= abs(v_max) and (self.can_move_airbound or not self.airbound):
            if self.can_move_airbound or not self.airbound:
                self.speed -= acc
                if self.speed < -v_max:
                    self.speed = -v_max
            self.accelerating = True

    def move_up(self):
        if self.on_ladder:
            if self.gravity - 2 < -self.max_speed_ladder:
                self.gravity = -self.max_speed_ladder+1
            else:
                self.gravity -= 2
            self.climbed = True
        elif self.in_lava:
            if self.gravity - self.agility_lava < -self.max_speed_lava:
                self.gravity = -self.max_speed_lava
            else:
                self.gravity -= self.agility_lava+1
        elif self.in_water:
            if self.gravity - self.agility_water < -self.max_speed_water:
                self.gravity = -self.max_speed_water
            else:
                self.gravity -= self.agility_water+1
        elif not self.airbound:
            self.gravity = -self.jump_force
            self.airbound = True

    def move_down(self):
        if self.on_ladder:
            if self.gravity + 2 > self.max_speed_ladder:
                self.gravity = self.max_speed_ladder
            else:
                self.gravity += 2
            self.climbed = True

    ############################ACTIONS_END############################

    def move(self):
        if self.in_lava:
            v_max = self.max_speed_lava
            acc = self.agility_lava
        elif self.in_water:
            v_max = self.max_speed_water
            acc = self.agility_water
        elif self.on_ladder:
            v_max = 2
            acc = 1
        else:
            v_max = self.max_speed
            acc = self.agility

        if self.airbound and not self.can_move_airbound:
            self.rect.x += self.speed

        else:
            if self.speed > v_max:
                self.speed -= 1
            elif self.speed < -v_max:
                self.speed += 1
            else:
                if not self.accelerating and self.speed > acc:
                    self.speed -= acc
                elif not self.accelerating and self.speed < - acc:
                    self.speed += acc
                elif not self.accelerating and abs(self.speed) <= abs(acc):
                    self.speed = 0
            self.rect.x += self.speed


        if abs(self.speed) > self.agility:
            self.on_left_wall = False
            self.on_right_wall = False
        if self.speed > 0:
            self.on_left_wall = False
        elif self.speed < 0:
            self.on_right_wall = False
        self.accelerating = False

    def apply_gravity(self):
        # prevent jump ability when dropped from obstacle
        if self.gravity != 0:
            self.airbound = True
        if self.on_ladder:
            if not self.climbed:
                self.gravity = 0
            self.climbed = False
        elif self.in_lava or self.in_water:
            if self.gravity <= 3.5:
                self.gravity += 0.5
            else:
                if self.gravity >= 6:
                    self.gravity -= 2
                else:
                    self.gravity = 4
        else:
            self.gravity += 1
        self.rect.y += self.gravity

    def reset_motion_index(self):
        if self.animation != self.last_animation:
            self.motion_index = 0

    def take_damage(self, amount):
        if self.shield > 0:
            if self.op_shield:
                if amount >= self.shield:
                    self.shield = 0
                else:
                    self.shield -= amount
            else:
                if amount >= self.shield:
                    amount -= self.shield
                    self.shield = 0
                    self.hp -= amount
                else:
                    self.shield -= amount
        else:
            if amount >= self.hp:
                self.hp = 0
            else:
                self.hp -= amount

    def receive_knockback(self, vector):
        self.speed += int(vector[0])
        if vector[1] <= 0 or self.airbound:
            self.gravity += int(vector[1])

    def set_position(self, x, y):
        self.rect.x = x
        self.rect.y = y

    def drawing(self, img):
        self.image.fill((0, 0, 0, 0))
        self.image.blit(img, (0, 0))
        # self.mask = pygame.mask.from_surface(self.image)
        pygame.draw.rect(self.image, (255, 0, 0),
                         Rect(0, 0, self.width, self.height), 5)
        pygame.draw.rect(self.image, (180, 180, 180),
                         Rect(0, 0, self.width, 10))
        pygame.draw.rect(self.image, (255 - 255 * self.hp / self.max_hp, 255 * self.hp / self.max_hp, 0),
                         Rect(0, 0, self.width * self.hp / self.max_hp,
                              10))
        pygame.draw.rect(self.image, (255, 255, 255),
                         Rect(0, 0, self.width, 10), 1)
        # display shield
        pygame.draw.rect(self.image, (180, 180, 180),
                         Rect(0, 10, self.width, 10))
        pygame.draw.rect(self.image, (10, 213, 245), Rect(0, 10, self.width * self.shield / self.max_shield, 10))
        pygame.draw.rect(self.image, (255, 255, 255),
                         Rect(0, 10, self.width, 10), 1)

    # determine any collision, adapt movement accordingly
    def collision_detection(self):
        on_wall = self.on_left_wall or self.on_right_wall
        colliders = pygame.sprite.spritecollide(self, self.obstacles, False)

        on_ladder = False
        in_water = False
        in_lava = False
        if len(colliders) > 0:
            wall_colliders = []
            for col in colliders:
                if col.o_type == 2:
                    in_water = True
                if col.o_type == 3:
                    on_ladder = True
                if col.o_type == 4:
                    in_lava = True
                if col.o_type == 1:
                    wall_colliders.append(col)

            if len(wall_colliders) > 0:
                horizontal_right = False
                horizontal_boundary = None

                vertical_boundary = None
                vertically_down = False

                self.rect.x -= self.speed
                for col in wall_colliders:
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
                for col in wall_colliders:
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

        if in_lava:
            self.in_lava = True
        else:
            self.in_lava = False
        if in_water:
            self.in_water = True
        else:
            self.in_water = False
        if on_ladder:
            self.on_ladder = True
        else:
            self.on_ladder = False
