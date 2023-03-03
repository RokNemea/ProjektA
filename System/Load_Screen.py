import pygame

pygame.init()

game_paused = False


def pause_screen():
    while game_paused:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    game_running = True
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
