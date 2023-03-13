import pygame
import pygame_gui
import io

pygame.init()

manager = pygame_gui.UIManager((1920, 1080))

clock = pygame.time.Clock()

return_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((350, 275), (100, 50)),
                                            text='Return',
                                            manager=manager)
resume_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((550, 275), (100, 50)),
                                             text='Resume',
                                             manager=manager)
background_colour = pygame.Surface((1920, 1080))
background_colour.fill([170, 170, 170])
background_colour.set_alpha(5)


def option_menu(screen, pgame):
    option_running = True
    returnvalue = ''

    screen.blit(pygame.image.load('System/temporary/background.jpg'), (0, 0))

    while option_running:
        for event in pgame.event.get():
            if event.type == pgame.QUIT:
                pgame.quit()
                exit()
            if event.type == pygame_gui.UI_BUTTON_PRESSED:
                if event.ui_element == return_button:
                    option_running = False
                if event.ui_element == resume_button:
                    option_running = False
                    returnvalue = 'game'
            manager.process_events(event)
        #screen.blit(background_colour, (0, 0))
        manager.update(30)
        manager.draw_ui(screen)
        pgame.display.update()
        clock.tick(30)
    return returnvalue
