import pygame
from sys import exit

pygame.init()
screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption('Project A: Secret of the Names')
clock = pygame.time.Clock()
title = pygame.font.Font('font/Pixeltype.ttf', 50)

pos = (0,0)

title_surface = title.render('Project A: Secret of the Names', False, 'Red')
test_surface = pygame.Surface((100,200))
sky = pygame.image.load('images/sky.png')
sky = pygame.transform.scale(sky, (800, 550))
ground = pygame.image.load('images/ground.png')
ground = pygame.transform.scale(ground, (800, 700))


test_surface.fill('Red')

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    screen.blit(test_surface, (pos))
    screen.blit(sky, (0,0))
    screen.blit(ground,(0,0))
    screen.blit(title_surface, (300,50))

    pygame.display.update()
    clock.tick(60)