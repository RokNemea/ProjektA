import pygame

pygame.init()

screen = pygame.display.set_mode((1920, 1080))
pygame.display.set_caption('Project A: Secret of the Names')
clock = pygame.time.Clock()
game_running = True

sky = pygame.image.load('images/sky.png').convert_alpha()
sky = pygame.transform.scale(sky, (1920, 1080))


def postGame_summary(screen, pgame):
    returnvalue = ''
    postgame_running = True
    while postgame_running:
        for event in pgame.event.get():
            if event.type == pgame.QUIT:
                pgame.quit()
                exit()
            keys = pgame.key.get_pressed()
            if keys[pgame.K_ESCAPE]:
                returnvalue = 'pause'
                postgame_running = not postgame_running
            if keys[pgame.K_RETURN]:
                returnvalue = 'menu'
                postgame_running = not postgame_running

        screen.blit(sky, (0, 0))
        pgame.display.update()
        clock.tick(60)
    return returnvalue