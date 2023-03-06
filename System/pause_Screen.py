import pygame

pygame.init()

clock = pygame.time.Clock()

background_colour = pygame.Surface((1920, 1080))
background_colour.fill([170, 170, 170])
background_image = pygame.image.load('images/System/loadscreen_background.png')


def pause_screen(screen, game):
    while True:
        for event in game.event.get():
            if event.type == game.KEYDOWN:
                if event.key == game.K_ESCAPE:
                    return
            if event.type == game.QUIT:
                game.quit()
                exit()

        screen.blit(background_colour, (0, 0))
        game.display.update()
        clock.tick(60)
