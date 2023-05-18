import pygame.transform
import json
from pygame.locals import *

import projectA.Entities.Enums as Enums
import projectA.Entities.Movable as Movable


class Enemy(Movable.Movable):
    def __init__(self, game, kind, x, y):
        super().__init__(game, x, y)
        self.kind = kind
        self.motion = Enums.Motion.IDLE

    def animate(self):
        pass

    def choose_action(self):
        pass

    def die(self):
        self.kill()

    def perform_action(self):
        if self.hp <= 0:
            self.die()

    def update(self):
        self.choose_action()
        self.perform_action()
        self.apply_gravity()
        self.move()
        self.collision_detection()
        self.animate()


class HumanLike(Enemy):
    def __init__(self, game, kind, x, y):
        super().__init__(game, kind, x, y)

        # load properties
        with open("Entities/enemy_specs/human_likes.json", 'r') as f:
            data = json.load(f)
        for en in data:
            if int(en.get("kind")) == self.kind:
                self.width = en.get("width")
                self.height = en.get("height")
                self.max_hp = en.get("hp")
                self.hp = self.max_hp
                self.max_shield = en.get("shield")
                self.op_shield = en.get("op_shield")
                self.max_speed = en.get("max_speed")
                self.max_speed_water = en.get("max_speed_water")
                self.max_speed_lava = en.get("max_speed_lava")
                self.max_speed_ladder = en.get("max_speed_ladder")
                self.agility = en.get("agility")
                self.agility_water = en.get("agility_water")
                self.agility_lava = en.get("agility_lava")
                self.agility_ladder = en.get("agility_ladder")
                self.jump_force = en.get("jump_force")
                self.can_move_airbound = en.get("can_move_airbound")
                self.max_oxygen = en.get("oxygen")
                self.lava_resistance = en.get("lava_resistance")

        self.shield = self.max_shield
        self.oxygen = self.max_oxygen
        self.image = pygame.Surface([self.width, self.height], pygame.SRCALPHA, 32)
        self.image = self.image.convert_alpha()

        self.rect = Rect(x, y, self.width, self.height)

        enemy_walk1 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/walk1.png').convert_alpha()
        enemy_walk1 = pygame.transform.scale(enemy_walk1, (self.width, self.height))
        enemy_walk2 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/walk2.png').convert_alpha()
        enemy_walk2 = pygame.transform.scale(enemy_walk2, (self.width, self.height))
        enemy_walk3 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/walk3.png').convert_alpha()
        enemy_walk3 = pygame.transform.scale(enemy_walk3, (self.width, self.height))
        enemy_walk4 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/walk4.png').convert_alpha()
        enemy_walk4 = pygame.transform.scale(enemy_walk4, (self.width, self.height))
        self.enemy_walk = [enemy_walk1, enemy_walk2, enemy_walk3, enemy_walk4]

        enemy_jump1 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/jump1.png').convert_alpha()
        enemy_jump1 = pygame.transform.scale(enemy_jump1, (self.width, self.height))
        enemy_jump2 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/jump2.png').convert_alpha()
        enemy_jump2 = pygame.transform.scale(enemy_jump2, (self.width, self.height))
        enemy_jump3 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/jump3.png').convert_alpha()
        enemy_jump3 = pygame.transform.scale(enemy_jump3, (self.width, self.height))
        enemy_jump4 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/jump4.png').convert_alpha()
        enemy_jump4 = pygame.transform.scale(enemy_jump4, (self.width, self.height))
        self.enemy_jump = [enemy_jump1, enemy_jump2, enemy_jump3, enemy_jump4]

        enemy_hit1 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/hit1.png').convert_alpha()
        enemy_hit1 = pygame.transform.scale(enemy_hit1, (self.width, self.height))
        enemy_hit2 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/hit2.png').convert_alpha()
        enemy_hit2 = pygame.transform.scale(enemy_hit2, (self.width, self.height))
        enemy_hit3 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/hit3.png').convert_alpha()
        enemy_hit3 = pygame.transform.scale(enemy_hit3, (self.width, self.height))
        self.enemy_hit = [enemy_hit1, enemy_hit2, enemy_hit3]

        enemy_run1 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/run1.png').convert_alpha()
        enemy_run1 = pygame.transform.scale(enemy_run1, (self.width, self.height))
        enemy_run2 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/run2.png').convert_alpha()
        enemy_run2 = pygame.transform.scale(enemy_run2, (self.width, self.height))
        enemy_run3 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/run3.png').convert_alpha()
        enemy_run3 = pygame.transform.scale(enemy_run3, (self.width, self.height))
        enemy_run4 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/run3.png').convert_alpha()
        enemy_run4 = pygame.transform.scale(enemy_run4, (self.width, self.height))
        self.enemy_run = [enemy_run1, enemy_run2, enemy_run3, enemy_run4]

        enemy_slash1 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/slash1.png').convert_alpha()
        enemy_slash1 = pygame.transform.scale(enemy_slash1, (self.width, self.height))
        enemy_slash2 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/slash2.png').convert_alpha()
        enemy_slash2 = pygame.transform.scale(enemy_slash2, (self.width, self.height))
        enemy_slash3 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/slash3.png').convert_alpha()
        enemy_slash3 = pygame.transform.scale(enemy_slash3, (self.width, self.height))
        enemy_slash4 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/slash3.png').convert_alpha()
        enemy_slash4 = pygame.transform.scale(enemy_slash4, (self.width, self.height))
        self.enemy_slash = [enemy_slash1, enemy_slash2, enemy_slash3, enemy_slash4]

        enemy_climb1 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/climb1.png').convert_alpha()
        enemy_climb1 = pygame.transform.scale(enemy_climb1, (self.width, self.height))
        enemy_climb2 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/climb2.png').convert_alpha()
        enemy_climb2 = pygame.transform.scale(enemy_climb2, (self.width, self.height))
        enemy_climb3 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/climb3.png').convert_alpha()
        enemy_climb3 = pygame.transform.scale(enemy_climb3, (self.width, self.height))
        enemy_climb4 = pygame.image.load(f'images/Enemies/Enemy{self.kind}/climb3.png').convert_alpha()
        enemy_climb4 = pygame.transform.scale(enemy_climb4, (self.width, self.height))
        self.enemy_climb = [enemy_climb1, enemy_climb2, enemy_climb3, enemy_climb4]

    def animate(self):
        self.motion_index += 0.1
        self.reset_motion_index()
        if self.animation == Enums.Motion.WALK_RIGHT:
            self.drawing(self.enemy_walk[int(self.motion_index)])
            if self.motion_index >= 3:
                self.motion_index = 0
        elif self.animation == Enums.Motion.WALK_LEFT:
            self.drawing(pygame.transform.flip(self.enemy_walk[int(self.motion_index)], True, False))
            if self.motion_index >= 3:
                self.motion_index = 0
        elif self.animation == Enums.Motion.IDLE:
            if self.last_direction_right:
                self.drawing(self.enemy_walk[0])
            else:
                self.drawing(pygame.transform.flip(self.enemy_walk[0], True, False))
        self.last_animation = self.animation

    def choose_action(self):
        pass
        # follow player around
        #if self.game.player1.rect.x < self.rect.x:
            #self.motion = Enums.Motion.WALK_LEFT
        ##elif self.game.player1.rect.x > self.rect.x:
            #self.motion = Enums.Motion.WALK_RIGHT


    def perform_action(self):
        super(HumanLike, self).perform_action()
        # move acording to chosen action
        if self.motion == Enums.Motion.WALK_RIGHT:
            self.move_right()
        if self.motion == Enums.Motion.WALK_LEFT:
            self.move_left()

        # determine movement for animation
        if self.speed > 0:
            self.animation = Enums.Motion.WALK_RIGHT
            self.last_direction_right = True
        elif self.speed < 0:
            self.animation = Enums.Motion.WALK_LEFT
            self.last_direction_right = False
        else:
            self.animation = Enums.Motion.IDLE

