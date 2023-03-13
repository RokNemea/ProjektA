from enum import Enum


class Motion(Enum):
    IDLE = 0
    WALK_LEFT = 1
    WALK_RIGHT = 2
    JUMP_LEFT = 3
    JUMP_RIGHT = 4


class Enemies(Enum):
    SOLDIER = 0
    KING = 1
