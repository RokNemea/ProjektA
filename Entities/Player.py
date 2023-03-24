import pygame
from .Projectiles import Projectile
from .Movable import *


class Player(Movable):
    def __init__(self, game, number, x, y):
        super().__init__(game, x, y)

        # load properties
        with open("Entities/player_specs/players.json", 'r') as f:
            data = json.load(f)
        for p in data:
            if p.get("number") == number:
                self.max_speed = p.get("max_speed")
                self.agility = p.get("agility")
                self.width = p.get("width")
                self.height = p.get("height")
                self.jump_force = p.get("jump_force")
                self.max_hp = p.get("max_hp")
                self.max_shield = p.get("max_shield")
                self.max_mana = p.get("max_mana")
                self.can_move_airbound = p.get("can_move_airbound")
                self.op_shield = p.get("op_shield")
                self.abilities = p.get("abilities")

        self.hp = self.max_hp
        self.shield = self.max_shield
        self.mana = self.max_mana
        self.airbound = False
        player_walk1 = pygame.image.load(f'images/Characters/Character{number}/walk1.png').convert_alpha()
        player_walk1 = pygame.transform.scale(player_walk1, (self.width, self.height))
        player_walk2 = pygame.image.load(f'images/Characters/Character{number}/walk2.png').convert_alpha()
        player_walk2 = pygame.transform.scale(player_walk2, (self.width, self.height))
        player_walk3 = pygame.image.load(f'images/Characters/Character{number}/walk3.png').convert_alpha()
        player_walk3 = pygame.transform.scale(player_walk3, (self.width, self.height))
        player_walk4 = pygame.image.load(f'images/Characters/Character{number}/walk4.png').convert_alpha()
        player_walk4 = pygame.transform.scale(player_walk4, (self.width, self.height))
        self.player_walk = [player_walk1, player_walk2, player_walk3, player_walk4]

        player_jump1 = pygame.image.load(f'images/Characters/Character{number}/jump1.png').convert_alpha()
        player_jump1 = pygame.transform.scale(player_jump1, (self.width, self.height))
        player_jump2 = pygame.image.load(f'images/Characters/Character{number}/jump2.png').convert_alpha()
        player_jump2 = pygame.transform.scale(player_jump2, (self.width, self.height))
        player_jump3 = pygame.image.load(f'images/Characters/Character{number}/jump3.png').convert_alpha()
        player_jump3 = pygame.transform.scale(player_jump3, (self.width, self.height))
        player_jump4 = pygame.image.load(f'images/Characters/Character{number}/jump4.png').convert_alpha()
        player_jump4 = pygame.transform.scale(player_jump4, (self.width, self.height))
        self.player_jump = [player_jump1, player_jump2, player_jump3, player_jump4]

        player_hit1 = pygame.image.load(f'images/Characters/Character{number}/hit1.png').convert_alpha()
        player_hit1 = pygame.transform.scale(player_hit1, (self.width, self.height))
        player_hit2 = pygame.image.load(f'images/Characters/Character{number}/hit2.png').convert_alpha()
        player_hit2 = pygame.transform.scale(player_hit2, (self.width, self.height))
        player_hit3 = pygame.image.load(f'images/Characters/Character{number}/hit3.png').convert_alpha()
        player_hit3 = pygame.transform.scale(player_hit3, (self.width, self.height))
        self.player_hit = [player_hit1, player_hit2, player_hit3]

        player_run1 = pygame.image.load(f'images/Characters/Character{number}/run1.png').convert_alpha()
        player_run1 = pygame.transform.scale(player_run1, (self.width, self.height))
        player_run2 = pygame.image.load(f'images/Characters/Character{number}/run2.png').convert_alpha()
        player_run2 = pygame.transform.scale(player_run2, (self.width, self.height))
        player_run3 = pygame.image.load(f'images/Characters/Character{number}/run3.png').convert_alpha()
        player_run3 = pygame.transform.scale(player_run3, (self.width, self.height))
        player_run4 = pygame.image.load(f'images/Characters/Character{number}/run3.png').convert_alpha()
        player_run4 = pygame.transform.scale(player_run4, (self.width, self.height))
        self.player_run = [player_run1, player_run2, player_run3, player_run4]

        player_slash1 = pygame.image.load(f'images/Characters/Character{number}/slash1.png').convert_alpha()
        player_slash1 = pygame.transform.scale(player_slash1, (self.width, self.height))
        player_slash2 = pygame.image.load(f'images/Characters/Character{number}/slash2.png').convert_alpha()
        player_slash2 = pygame.transform.scale(player_slash2, (self.width, self.height))
        player_slash3 = pygame.image.load(f'images/Characters/Character{number}/slash3.png').convert_alpha()
        player_slash3 = pygame.transform.scale(player_slash3, (self.width, self.height))
        player_slash4 = pygame.image.load(f'images/Characters/Character{number}/slash3.png').convert_alpha()
        player_slash4 = pygame.transform.scale(player_slash4, (self.width, self.height))
        self.player_slash = [player_slash1, player_slash2, player_slash3, player_slash4]

        player_climb1 = pygame.image.load(f'images/Characters/Character{number}/climb1.png').convert_alpha()
        player_climb1 = pygame.transform.scale(player_climb1, (self.width, self.height))
        player_climb2 = pygame.image.load(f'images/Characters/Character{number}/climb2.png').convert_alpha()
        player_climb2 = pygame.transform.scale(player_climb2, (self.width, self.height))
        player_climb3 = pygame.image.load(f'images/Characters/Character{number}/climb3.png').convert_alpha()
        player_climb3 = pygame.transform.scale(player_climb3, (self.width, self.height))
        player_climb4 = pygame.image.load(f'images/Characters/Character{number}/climb3.png').convert_alpha()
        player_climb4 = pygame.transform.scale(player_climb4, (self.width, self.height))
        self.player_climb = [player_climb1, player_climb2, player_climb3, player_climb4]

        self.image = pygame.Surface([self.width, self.height], pygame.SRCALPHA, 32)
        self.image = self.image.convert_alpha()
        self.rect = Rect(x, y - self.height, self.width, self.height)
        self.drawing(self.player_walk[0])

    def player_input(self):
        keys = pygame.key.get_pressed()

        # airbound if no direction change while airbound allowed
        if not (keys[pygame.K_a] and keys[pygame.K_d]) and (not self.airbound or self.can_move_airbound):
            # accelerate right
            if keys[pygame.K_d]:
                self.speed += self.agility
                if self.speed > self.max_speed:
                    self.speed = self.max_speed
            # accelerate left
            if keys[pygame.K_a]:
                self.speed -= self.agility
                if self.speed < -self.max_speed:
                    self.speed = -self.max_speed

        # jump
        if keys[pygame.K_w] and not self.airbound:
            self.gravity = -self.jump_force
            self.airbound = True

        # use no.0 ability by pressing e
        if keys[pygame.K_e] and self.abilities[0][2] == 0:
            self.abilities[0][2] = self.abilities[0][1]
            target_x, target_y = pygame.mouse.get_pos()
            center_x = self.rect.x + self.width / 2
            center_y = self.rect.y + self.height / 2
            self.game.projectiles.add(
                Projectile(self.game, self, True, 1, center_x, center_y, [target_x - 960, target_y - 540]))

        # airbound if no direction change while airbound allowed
        if not keys[pygame.K_d] and not keys[pygame.K_a] and (not self.airbound or self.can_move_airbound):
            if abs(self.speed) <= self.agility:
                self.speed = 0
            else:
                if self.speed < 0:
                    self.speed += self.agility
                elif self.speed > 0:
                    self.speed -= self.agility

    def drawing(self, img):
        super(Player, self).drawing(img)
        # display shield
        pygame.draw.rect(self.image, (180, 180, 180),
                         Rect(0, 20, self.width, 10))
        pygame.draw.rect(self.image, (180, 90, 255), Rect(0, 20, self.width * self.shield / self.max_shield, 10))

    # choose correct image depending on motion and frame
    def animate(self):
        self.reset_motion_index()
        if self.animation == Motion.IDLE:
            if self.last_direction_right:
                self.drawing(self.player_walk[0])
            else:
                self.drawing(pygame.transform.flip(self.player_walk[0], True, False))
        elif self.animation == Motion.JUMP_RIGHT:
            self.motion_index += 0.1
            self.drawing(self.player_jump[int(self.motion_index)])
            if self.motion_index >= 3:
                self.motion_index = 0
        elif self.animation == Motion.JUMP_LEFT:
            self.motion_index += 0.1
            self.drawing(pygame.transform.flip(self.player_jump[int(self.motion_index)], True, False))
            if self.motion_index >= 3:
                self.motion_index = 0
        elif self.animation == Motion.WALK_RIGHT:
            self.motion_index += 0.1
            self.drawing(self.player_walk[int(self.motion_index)])
            if self.motion_index >= 3:
                self.motion_index = 0
        elif self.animation == Motion.WALK_LEFT:
            self.motion_index += 0.1
            self.drawing(pygame.transform.flip(self.player_walk[int(self.motion_index)], True, False))
            if self.motion_index >= 3:
                self.motion_index = 0
        self.last_animation = self.animation

        # draw ability icons

    def handle_cooldowns(self):
        for ability in self.abilities:
            if ability[2] != 0:
                ability[2] -= 1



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

    def determine_movement(self):
        # determine movement for animation, update last Direction
        if self.airbound:
            if self.speed > 0 or (self.speed == 0 and self.last_direction_right):
                self.animation = Motion.JUMP_RIGHT
                self.last_direction_right = True
            else:
                self.animation = Motion.JUMP_LEFT
                self.last_direction_right = False
        else:
            if self.speed > 0:
                self.animation = Motion.WALK_RIGHT
                self.last_direction_right = True
            elif self.speed < 0:
                self.animation = Motion.WALK_LEFT
                self.last_direction_right = False
            else:
                self.animation = Motion.IDLE

    def set_position(self, x, y):
        self.rect.x = x
        self.rect.y = y

    def update(self):
        self.handle_cooldowns()
        self.player_input()
        self.apply_gravity()
        self.move()
        self.collision_detection()
        self.determine_movement()
        self.animate()
