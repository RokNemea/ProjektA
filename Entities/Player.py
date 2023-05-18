import pygame
import json
from pygame.locals import *

import projectA.Entities.Ability as Ability
import projectA.Entities.Enums as Enums
import projectA.Entities.Weapon as Weapon
import projectA.Entities.Movable as Movable


class Player(Movable.Movable):
    def __init__(self, game, number, weapons, x, y):
        super().__init__(game, x, y)

        # init weapons
        self.weapons = []
        with open("Entities/weapon_specs/weapons.json", 'r') as f:
            weapon_data = json.load(f)
        data1stW = weapon_data[weapons[0]]
        self.weapons.append(Weapon.Weapon(game, self, data1stW.get("cooldown"), data1stW.get("damage"), data1stW.get("knockback"), data1stW.get("friendly_fire"), data1stW.get("hitboxes")))
        data2ndW = weapon_data[weapons[1]]
        self.weapons.append(Weapon.Weapon(game, self, data2ndW.get("cooldown"), data2ndW.get("damage"), data2ndW.get("knockback"),
                                   data2ndW.get("friendly_fire"), data2ndW.get("hitboxes")))
        self.equipped_weapon = self.weapons[0]
        ability_list = []

        # load properties
        with open("Entities/player_specs/players.json", 'r') as f:
            player_data = json.load(f)
        for p in player_data:
            if p.get("number") == number:
                self.max_speed = p.get("max_speed")
                self.max_speed_water = p.get("max_speed_water")
                self.max_speed_lava = p.get("max_speed_lava")
                self.max_speed_ladder = p.get("max_speed_ladder")
                self.agility = p.get("agility")
                self.agility_water = p.get("agility_water")
                self.agility_lava = p.get("agility_lava")
                self.width = p.get("width")
                self.height = p.get("height")
                self.jump_force = p.get("jump_force")
                self.max_hp = p.get("max_hp")
                self.max_shield = p.get("max_shield")
                self.max_mana = p.get("max_mana")
                self.mana_refill_speed = p.get("mana_refill_speed")
                self.can_move_airbound = p.get("can_move_airbound")
                self.max_oxygen = p.get("oxygen")
                self.oxygen_refill_speed = p.get("oxygen_refill_speed")
                self.lava_resistance = p.get("lava_resistance")
                self.op_shield = p.get("op_shield")
                ability_list = p.get("abilities")

        self.abilities = []
        for a in ability_list:
            self.abilities.append(Ability.Ability(Enums.Abilities(a[0]), self.game, self, a[1], a[2]))
        self.hp = self.max_hp
        self.shield = self.max_shield
        self.mana = self.max_mana
        self.oxygen = self.max_oxygen
        self.keys_move_right = []
        self.keys_move_left = []
        self.keys_move_up = []
        self.keys_move_down = []
        self.keys_first_ability = []
        self.keys_second_ability = []
        self.keys_third_ability = []
        self.keys_attack = []
        self.keys_block = []
        self.keys_switch_weapon = []
        self.airbound = False
        self.counter = 0

        # animation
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
        self.drawing(self.player_walk[0])

        # collision
        self.rect = Rect(x, y - self.height, self.width, self.height)

        # control
        self.load_keybindings()

    #-----------------------------ROUTINE-----------------------------

    def player_input(self):
        keys = pygame.key.get_pressed()
        pressed = False

        # accelerate right
        for key in self.keys_move_right:
            if keys[key]:
                pressed = True
        if pressed:
            self.move_right()
            pressed = False

        # accelerate left
        for key in self.keys_move_left:
            if keys[key]:
                pressed = True
        if pressed:
            self.move_left()
            pressed = False

        # move_upwards
        for key in self.keys_move_up:
            if keys[key]:
                pressed = True
        if pressed:
            self.move_up()
            pressed = False

        # move_downwards
        for key in self.keys_move_down:
            if keys[key]:
                pressed = True
        if pressed:
            print("down")
            self.move_down()
            pressed = False

        # use first ability
        for key in self.keys_first_ability:
            if keys[key]:
                pressed = True
        if pressed:
            self.first_ability()
            pressed = False

        # use second ability
        for key in self.keys_second_ability:
            if keys[key]:
                pressed = True
        if pressed:
            self.second_ability()
            pressed = False

        # use third ability
        for key in self.keys_third_ability:
            if keys[key]:
                pressed = True
        if pressed:
            self.third_ability()
            pressed = False

        # attack
        for key in self.keys_attack:
            if keys[key]:
                pressed = True
        if pressed:
            self.attack()
            pressed = False

        # block
        for key in self.keys_block:
            if keys[key]:
                pressed = True
        if pressed:
            self.block()
            pressed = False

        # switch weapons
        for key in self.keys_switch_weapon:
            if keys[key]:
                pressed = True
        if pressed:
            self.switch_weapon()
            pressed = False

    def drawing(self, img):
        super(Player, self).drawing(img)
        # display mana
        pygame.draw.rect(self.image, (180, 180, 180),
                         Rect(0, 25, self.width, 10))
        pygame.draw.rect(self.image, (64, 7, 171), Rect(0, 25, self.width * self.mana / self.max_mana, 10))
        pygame.draw.rect(self.image, (255, 255, 255), Rect(0, 25, self.width, 10), 1)

    # choose correct image depending on motion and frame
    def animate(self):
        self.reset_motion_index()
        if self.animation == Enums.Motion.IDLE:
            if self.last_direction_right:
                self.drawing(self.player_walk[0])
            else:
                self.drawing(pygame.transform.flip(self.player_walk[0], True, False))
        elif self.animation == Enums.Motion.JUMP_RIGHT:
            self.motion_index += 0.1
            self.drawing(self.player_jump[int(self.motion_index)])
            if self.motion_index >= 3:
                self.motion_index = 0
        elif self.animation == Enums.Motion.JUMP_LEFT:
            self.motion_index += 0.1
            self.drawing(pygame.transform.flip(self.player_jump[int(self.motion_index)], True, False))
            if self.motion_index >= 3:
                self.motion_index = 0
        elif self.animation == Enums.Motion.WALK_RIGHT:
            self.motion_index += 0.1
            self.drawing(self.player_walk[int(self.motion_index)])
            if self.motion_index >= 3:
                self.motion_index = 0
        elif self.animation == Enums.Motion.WALK_LEFT:
            self.motion_index += 0.1
            self.drawing(pygame.transform.flip(self.player_walk[int(self.motion_index)], True, False))
            if self.motion_index >= 3:
                self.motion_index = 0
        elif self.animation == Enums.Motion.CLIMB:
            self.motion_index += 0.1
            if self.gravity == 0:
                self.motion_index = 0
            self.drawing(self.player_climb[int(self.motion_index)])
            if self.motion_index >= 3:
                self.motion_index = 0

        self.last_animation = self.animation

    def handle_cooldowns_and_mana(self):
        for ability in self.abilities:
            ability.decrement_cooldown()
        if self.mana >= self.max_mana - self.mana_refill_speed:
            self.mana = self.max_mana
        else:
            self.mana += self.mana_refill_speed

    def execute_Effects(self):
        if self.in_lava:
            if self.counter % 30 == 2:
                self.take_damage(100/self.lava_resistance)
        if self.in_water or self.in_lava:
            if self.oxygen == 0:
                if self.counter % 30 == 2:
                    self.take_damage(5)
            else:
                self.oxygen -= 1


    def determine_movement(self):
        # determine movement for animation, update last Direction
        if self.on_ladder:
            self.animation = Enums.Motion.CLIMB
            return
        if self.airbound:
            if self.speed > 0 or (self.speed == 0 and self.last_direction_right):
                self.animation = Enums.Motion.JUMP_RIGHT
                self.last_direction_right = True
            else:
                self.animation = Enums.Motion.JUMP_LEFT
                self.last_direction_right = False
        else:
            if self.speed > 0:
                self.animation = Enums.Motion.WALK_RIGHT
                self.last_direction_right = True
            elif self.speed < 0:
                self.animation = Enums.Motion.WALK_LEFT
                self.last_direction_right = False
            else:
                self.animation = Enums.Motion.IDLE

    #--------------------------ROUTINE_END----------------------------

    #---------------------------HELPER-------------------------------

    def load_keybindings(self):
        keys = {
            "1": pygame.K_1,
            "2": pygame.K_2,
            "3": pygame.K_3,
            "4": pygame.K_4,
            "5": pygame.K_5,
            "6": pygame.K_6,
            "7": pygame.K_7,
            "8": pygame.K_8,
            "9": pygame.K_9,
            "0": pygame.K_0,
            "a": pygame.K_a,
            "b": pygame.K_b,
            "c": pygame.K_c,
            "d": pygame.K_d,
            "e": pygame.K_e,
            "f": pygame.K_f,
            "g": pygame.K_g,
            "h": pygame.K_h,
            "i": pygame.K_i,
            "j": pygame.K_j,
            "k": pygame.K_k,
            "l": pygame.K_l,
            "m": pygame.K_m,
            "n": pygame.K_n,
            "o": pygame.K_o,
            "p": pygame.K_p,
            "q": pygame.K_q,
            "r": pygame.K_r,
            "s": pygame.K_s,
            "t": pygame.K_t,
            "u": pygame.K_u,
            "v": pygame.K_v,
            "w": pygame.K_w,
            "x": pygame.K_x,
            "y": pygame.K_y,
            "z": pygame.K_z,
            "right": pygame.K_RIGHT,
            "left": pygame.K_LEFT,
            "up": pygame.K_UP,
            "down": pygame.K_DOWN,
            "rshift": pygame.K_RSHIFT,
            "lshift": pygame.K_LSHIFT,
            "rctrl": pygame.K_RCTRL,
            "lctrl": pygame.K_LCTRL,
            "lalt": pygame.K_LALT,
            "ralt": pygame.K_LALT,
            "capslock": pygame.K_CAPSLOCK,
            "tab": pygame.K_TAB,
            "backspace": pygame.K_BACKSPACE,
            "return": pygame.K_RETURN,
            "escape": pygame.K_ESCAPE,
            "space": pygame.K_SPACE,
            "comma": pygame.K_COMMA,
            "minus": pygame.K_MINUS,
            "period": pygame.K_PERIOD
        }
        with open("Settings/keybindings.json", "r") as file:
            kb = json.load(file)

        for symbol in kb.get("move_right"):
            self.keys_move_right.append(keys.get(symbol))

        for symbol in kb.get("move_left"):
            self.keys_move_left.append(keys.get(symbol))

        for symbol in kb.get("move_up"):
            self.keys_move_up.append(keys.get(symbol))

        for symbol in kb.get("move_down"):
            self.keys_move_down.append(keys.get(symbol))

        for symbol in kb.get("first_ability"):
            self.keys_first_ability.append(keys.get(symbol))

        for symbol in kb.get("second_ability"):
            self.keys_second_ability.append(keys.get(symbol))

        for symbol in kb.get("third_ability"):
            self.keys_third_ability.append(keys.get(symbol))

        for symbol in kb.get("attack"):
            self.keys_attack.append(keys.get(symbol))

        for symbol in kb.get("block"):
            self.keys_block.append(keys.get(symbol))

        for symbol in kb.get("switch_weapon"):
            self.keys_switch_weapon.append(keys.get(symbol))

    #---------------------------HELPER_END-------------------------

    ############################ACTIONS############################

    def first_ability(self):
        self.abilities[0].activate()

    def second_ability(self):
        self.abilities[1].activate()

    def third_ability(self):
        self.abilities[2].activate()

    def attack(self):
        self.equipped_weapon.attack()

    def block(self):
        self.equipped_weapon.block()

    def switch_weapon(self):
        if self.equipped_weapon == self.weapons[0]:
            self.equipped_weapon = self.weapons[1]
        elif self.equipped_weapon == self.weapons[1]:
            self.equipped_weapon = self.weapons[0]

    ############################ACTIONS_END############################

    def update(self):
        self.handle_cooldowns_and_mana()
        self.player_input()
        self.apply_gravity()
        self.equipped_weapon.update()
        self.move()
        self.collision_detection()
        self.execute_Effects()
        self.determine_movement()
        self.animate()
        self.counter = (self.counter + 1) % 61
