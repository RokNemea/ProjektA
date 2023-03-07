import pygame
pygame.init()


def main_menu(screen, pgame):
    returnvalue = ''
    menu_running = True

    clock = pgame.time.Clock()
    sky = pgame.image.load('images/sky.png').convert_alpha()
    sky = pgame.transform.scale(sky, (1920, 1080))

    while menu_running:
        for event in pgame.event.get():
            if event.type == pgame.QUIT:
                pgame.quit()
                exit()
            keys = pgame.key.get_pressed()
            if keys[pgame.K_RETURN]:
                returnvalue = 'game'
                menu_running = not menu_running

        screen.blit(sky, (0, 0))
        pgame.display.update()
        clock.tick(60)
    return returnvalue



