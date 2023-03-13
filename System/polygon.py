import pygame
import math

pygame.init()


class pentagon():

    def __init__(self, rect_x, button_x, button_y):
        self.p1x = rect_x / 2 * math.cos(math.radians(18)) + 1920/2 - button_x / 2
        self.p1y = rect_x / 2 * math.sin(math.radians(18)) + 1080/2 - button_y / 2
        self.p2x = rect_x / 2 * math.cos(math.radians(90)) + 1920/2 - button_x / 2
        self.p2y = rect_x / 2 * math.sin(math.radians(90)) + 1080/2 - button_y / 2
        self.p3x = rect_x / 2 * math.cos(math.radians(162)) + 1920/2 - button_x / 2
        self.p3y = rect_x / 2 * math.sin(math.radians(162)) + 1080/2 - button_y / 2
        self.p4x = rect_x / 2 * math.cos(math.radians(234)) + 1920/2 - button_x / 2
        self.p4y = rect_x / 2 * math.sin(math.radians(234)) + 1080/2 - button_y / 2
        self.p5x = rect_x / 2 * math.cos(math.radians(306)) + 1920/2 - button_x / 2
        self.p5y = rect_x / 2 * math.sin(math.radians(306)) + 1080/2 - button_y / 2


def buttonpositioning(rect_x, rect_y, button_x, button_y, gewünschtes_eck):
    radius = rect_x / 2
    mid_delta_x = 960  # 1920/2
    mid_delta_y = 540  # 1080/2
    p1x = radius * math.cos(math.radians(18)) + mid_delta_x - button_x / 2
    p1y = radius * math.sin(math.radians(18)) + mid_delta_y - button_y / 2
    p2x = radius * math.cos(math.radians(90)) + mid_delta_x - button_x / 2
    p2y = radius * math.sin(math.radians(90)) + mid_delta_y - button_y / 2
    p3x = radius * math.cos(math.radians(162)) + mid_delta_x - button_x / 2
    p3y = radius * math.sin(math.radians(162)) + mid_delta_y - button_y / 2
    p4x = radius * math.cos(math.radians(234)) + mid_delta_x - button_x / 2
    p4y = radius * math.sin(math.radians(234)) + mid_delta_y - button_y / 2
    p5x = radius * math.cos(math.radians(306)) + mid_delta_x - button_x / 2
    p5y = radius * math.sin(math.radians(306)) + mid_delta_y - button_y / 2
