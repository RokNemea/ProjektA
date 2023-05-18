import projectA.Entities.DamageHitbox as DamageHitbox
import projectA.Entities.Player as Player
class Weapon:
    def __init__(self, game, parent, cooldown, damage, knockback, friendly_fire, hitboxes):
        self.game = game
        self.parent = parent
        self.cooldown = cooldown
        self.damage = damage
        self.knockback = knockback
        self.friendly_fire = friendly_fire
        self.hitboxes = hitboxes

        self.by_player = isinstance(self.parent, Player.Player)
        self.counter = 0
        self.attacking = False
        self.blocking = False
        self.already_hit_entities = set([])

    def attack(self):
        if self.counter == 0:
            self.attacking = True

    def block(self):
        if self.counter == 0:
            self.blocking = True

    def enemy_already_hit(self, victim):
        if victim not in self.already_hit_entities:
            self.already_hit_entities.add(victim)
            return True
        return False


    def update(self):
        if self.counter == self.cooldown:
            self.attacking = False
            self.blocking = False
            self.counter = 0
            self.already_hit_entities.clear()
        if self.attacking:
            if self.hitboxes.get(str(self.counter)) is not None:
                duration = self.hitboxes.get(str(self.counter)).get("duration")
                pos_x = self.hitboxes.get(str(self.counter)).get("center_pos")[0] + self.parent.rect.x + (self.parent.width/2)
                pos_y = self.hitboxes.get(str(self.counter)).get("center_pos")[1] + self.parent.rect.y + (
                            self.parent.height / 2)
                radius = self.hitboxes.get(str(self.counter)).get("radius")
                self.game.damageHitboxes.add(DamageHitbox.DamageHitbox(self.game, 0, self, False, self.by_player, self.friendly_fire, duration, self.damage, [pos_x, pos_y], radius, self.knockback))
            self.counter += 1

