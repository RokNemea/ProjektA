import random

import pygame
import pygame_gui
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


def levelSelection_screen(screen, pgame):
    selection_running = True
    returnvalue = ''
    i = random.randint(1,2)

    screen.blit(pygame.image.load(f'images/System/level_Selection_background/background_{i}.png').convert_alpha(), (0, 0))

    while selection_running:
        for event in pgame.event.get():
            if event.type == pgame.QUIT:
                pgame.quit()
                exit()
            if event.type == pygame_gui.UI_BUTTON_PRESSED:
                if event.ui_element == return_button:
                    selection_running = not selection_running
                if event.ui_element == resume_button:
                    selection_running = not selection_running
                    returnvalue = 'game'
            manager.process_events(event)
        screen.blit(background_colour, (0, 0))
        manager.update(30)
        manager.draw_ui(screen)
        pgame.display.update()
        clock.tick(30)
    return returnvalue