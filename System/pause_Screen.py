import pygame
import pygame_gui
import System.options_Screen
import System.polygon

pygame.init()

penta = System.polygon.pentagon(720, 100, 50)


manager = pygame_gui.UIManager((1920, 1080))

clock = pygame.time.Clock()

background_colour = pygame.Surface((1920, 1080))
background_colour.fill([170, 170, 170])
background_colour.set_alpha(5)
background_image = pygame.image.load('images/System/loadscreen_background.png')

resume_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((penta.p1x, penta.p1y), (100, 50)),
                                             text='Resume',
                                             manager=manager)
quit_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((penta.p2x, penta.p2y), (100, 50)),
                                           text='Quit',
                                           manager=manager)
stats_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((penta.p3x, penta.p3y), (100, 50)),
                                            text='Stats',
                                            manager=manager)
options_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((penta.p4x, penta.p4y), (100, 50)),
                                              text='Options',
                                              manager=manager)
difficulty_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((penta.p5x, penta.p5y), (100, 50)),
                                                 text='Difficulty',
                                                 manager=manager)

allbuttons = (resume_button, quit_button, stats_button, options_button, difficulty_button)


def pause_screen(screen, pgame):
    returnvalue = ''
    pausing = True
    for button in allbuttons:
        print(button.text)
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
            if event.type == pygame_gui.UI_BUTTON_PRESSED:
                if event.ui_element == resume_button:
                    pausing = not pausing
                    returnvalue = 'game'
                if event.ui_element == quit_button:
                    pausing = not pausing
                    returnvalue = 'menu'
                if event.ui_element == options_button:
                    for button in allbuttons:
                        button.hide()
                    next_screen = System.options_Screen.option_menu(screen, pgame)
                    if next_screen == 'menu':
                        pausing = not pausing
                        returnvalue = next_screen
                    if next_screen == 'game':
                        pausing = not pausing
                        returnvalue = next_screen
            manager.process_events(event)
        manager.update(30)
        screen.blit(background_colour, (0, 0))
        manager.draw_ui(screen)
        pgame.display.update()
        clock.tick(30)
    return returnvalue
