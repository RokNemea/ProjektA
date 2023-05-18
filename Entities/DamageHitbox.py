import pygame.sprite
from ..help_functions import *
from pygame.locals import *


class DamageHitbox(pygame.sprite.Sprite):
    def __init__(self, game, animation, parent, damage_parent_player, shot_by_player, friendly_fire, duration, damage, center_pos, radius, knockback):
        super().__init__()
        self.game = game
        self.animation_number = animation
        self.parent = parent
        self.duration = duration
        self.damage = damage
        self.center_pos = center_pos
        self.radius = radius
        self.knockback = knockback

        self.rect = Rect(center_pos[0] - radius, center_pos[1] - radius, 2 * radius, 2 * radius)
        self.targets = pygame.sprite.Group()

        if shot_by_player:
            for enemy in self.game.enemyGroup:
                self.targets.add(enemy)
            # only add players if friendly_fire
            if friendly_fire:
                for player in self.game.playerGroup:
                    # only add parent if damage_parent
                    if player == self.parent.parent:
                        if damage_parent_player:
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
                    if enemy == self.parent.parent:
                        if damage_parent_player:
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
        for col in colliders:
            if distance_point_rect(self.center_pos, col.rect) <= self.radius:
                diff_vector = vector_point_point2d(self.center_pos, (col.rect.x + (col.width / 2), col.rect.y + (col.height/2)))
                col.receive_knockback(change_vector_length(diff_vector, self.knockback))
                if self.parent.enemy_already_hit(col):
                    col.take_damage(self.damage)
                    self.targets.remove(col)



