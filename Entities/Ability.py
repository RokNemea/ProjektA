import pygame
import projectA.Entities.Enums as Enums
import projectA.Entities.Projectiles as Projectiles


class Ability:
    def __init__(self, kind, game, parent, max_cooldown, mana_consumption):
        self.kind = kind
        self.game = game
        self.parent = parent
        self.max_cooldown = max_cooldown
        self.cooldown = 0
        self.mana_consumption = mana_consumption
        self.icon = pygame.image.load(f'images/IngameUI/Abilities/{Enums.Abilities(self.kind).name}.jpg').convert_alpha()

    def decrement_cooldown(self):
        if self.cooldown > 0:
            self.cooldown -= 1

    def activate(self):
        if self.parent.mana >= self.mana_consumption and self.cooldown == 0:
            self.parent.mana -= self.mana_consumption
            self.cooldown = self.max_cooldown
            match self.kind:
                case Enums.Abilities.fireball:
                    self.fireballAbility()
                case _:
                    raise Exception

    def fireballAbility(self):
        target_x, target_y = pygame.mouse.get_pos()
        center_x = self.parent.rect.x + self.parent.width / 2
        center_y = self.parent.rect.y + self.parent.height / 2
        self.game.projectiles.add(
            Projectiles.Projectile(self.game, self.parent, True, 1, center_x, center_y, [target_x - 960, target_y - 540]))





