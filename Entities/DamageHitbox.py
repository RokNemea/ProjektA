import pygame.sprite
from help_functions import *
from pygame.locals import *


class DamageHitbox(pygame.sprite.Sprite):
    def __init__(self, game, animation_number, parent, damage_parent, shot_by_player, friendly_fire, duration, damage, center_pos, radius):
        super().__init__()
        self.game = game
        self.animation_number = animation_number
        self.parent = parent
        self.duration = duration
        self.damage = damage
        self.center_pos = center_pos
        self.radius = radius
        self.rect = Rect(center_pos[0] - radius, center_pos[1] - radius, 2 * radius, 2 * radius)
        self.already_hit = set([])
        self.targets = pygame.sprite.Group()

        if shot_by_player:
            for enemy in self.game.enemyGroup:
                self.targets.add(enemy)
            # only add players if friendly_fire
            if friendly_fire:
                for player in self.game.playerGroup:
                    # only add parent if damage_parent
                    if player == self.parent:
                        if damage_parent:
                            self.targets.add(player)
                    else:
                        self.targets.add(player)

        else:
            # shot by enemy
            for player in self.game.playerGroup:
                self.targets.add(player)
            # only add enemies if friendly_fire
            if friendly_fire:
                for enemy in self.game.enemyGroup:
                    # only add parent if damage_parent
                    if enemy == self.parent:
                        if damage_parent:
                            self.targets.add(enemy)
                    else:
                        self.targets.add(enemy)

        self.image = pygame.Surface([2*radius, 2*radius], pygame.SRCALPHA, 32).convert_alpha()

    def update(self):
        self.detect_collision()
        self.duration -= 1
        if self.duration <= 0:
            self.kill()
        self.detect_collision()
        self.animate()

    def animate(self):
        pygame.draw.circle(self.image, (255, 0, 0), (self.radius, self.radius), self.radius, 5)

    def detect_collision(self):
        colliders = pygame.sprite.spritecollide(self, self.targets, False)
        if len(colliders) > 0:
            for col in colliders:
                if col not in self.already_hit:
                    if distance_point_rect(self.center_pos, col.rect) <= self.radius:
                        col.take_damage(self.damage)
                        # remember hit collider
                        self.already_hit.add(col)



