import math
from pygame.locals import *


# returns the closest distance between point and rectangle
# returns -1, if point is in rectangle
def distance_point_rect(point, rect):
    rect_max_x = rect.x + rect.width
    rect_max_y = rect.y + rect.height
    """ q_:
    123
    456
    789
    """
    # left of rectangle
    if point[0] < rect.x:
        # above rectangle | q1
        if point[1] < rect.y:
            return math.dist(point, (rect.x, rect.y))

        # below rectangle | q7
        elif point[1] > rect_max_y:
            return math.dist(point, (rect.x, rect_max_y))

        # y-wise in rectangle | q4
        else:
            return rect.x - point[0]


    # right of rectangle
    elif point[0] > rect_max_x:
        # above rectangle | q3
        if point[1] < rect.y:
            return math.dist(point, (rect_max_x, rect.y))

        # below rectangle | q9
        elif point[1] > rect_max_y:
            return math.dist(point, (rect_max_x, rect_max_y))

        # y-wise in rectangle | q6
        else:
            return point[0] - rect_max_x

    # x-wise in rectangle
    else:
        # above rectangle | q2
        if point[1] < rect.y:
            return rect.y - point[1]

        # below rectangle | q8
        elif point[1] > rect_max_y:
            return point[1] - rect_max_y

        # y-wise in rectangle | q5
        else:
            return -1

def vector_point_point2d(start, to):
    x_dist = to[0] - start[0]
    y_dist = to[1] - start[1]
    return x_dist, y_dist

def distance_point_point(p1, p2):
    return math.dist(p1, p2)

def get_vector_length(vector):
    res = 0
    for xn in vector:
        res += xn**2
    return math.sqrt(res)

def norm_vector(vector):
    length = get_vector_length(vector)
    new_vector = list(vector)
    for i in range(len(new_vector)):
        new_vector[i] /= length
    return new_vector

def change_vector_length(vector, length):
    new_vector = norm_vector(vector)
    for i in range(len(new_vector)):
        new_vector[i] *= length
    return new_vector
