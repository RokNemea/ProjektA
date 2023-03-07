import pygame

pygame.init()

clock = pygame.time.Clock()

background_colour = pygame.Surface((1920, 1080))
background_colour.fill([170, 170, 170])
background_colour.set_alpha()
background_image = pygame.image.load('images/System/loadscreen_background.png')


def pause_screen(screen, pgame):
    returnvalue = ''
    pausing = True
    while pausing:
        for event in pgame.event.get():
            if event.type == pgame.KEYDOWN:
                if event.key == pgame.K_ESCAPE:
                    returnvalue = 'game'
                    pausing = not pausing
                if event.key == pgame.K_RETURN:
                    returnvalue = 'menu'
                    pausing = not pausing
            if event.type == pgame.QUIT:
                pgame.quit()
                exit()

        screen.blit(background_colour, (0, 0))
        pgame.display.update()
        clock.tick(30)
    return returnvalue
