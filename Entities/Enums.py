from enum import Enum


class Motion(Enum):
    IDLE = 0
    WALK_LEFT = 1
    WALK_RIGHT = 2
    JUMP_LEFT = 3
    JUMP_RIGHT = 4
    CLIMB = 5
    SWIM = 6

class Effects(Enum):
    LAVA = 0
    POISON = 1


class Abilities(Enum):
    fireball = 0
