import pygame
import pygame_gui
from PIL import Image, ImageFont, ImageDraw

pygame.init()

manager = pygame_gui.UIManager((1920, 1080))
start_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((350, 275), (100, 50)),
                                            text='Start',
                                            manager=manager)
quit_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((750, 275), (100, 50)),
                                           text='Quit',
                                           manager=manager)

#image_editable = ImageDraw.Draw(Image.open('images/System/Header/Header_M.png'))
header_m = pygame.image.load('images/System/Header/Header_M.png')
game_name = 'Project A: Secret of the Names'
#image_editable.text((15, 15), game_name, (237, 230, 211))


def main_menu(screen, pgame):
    returnvalue = ''
    menu_running = True

    clock = pgame.time.Clock()
    sky = pgame.image.load('images/sky.png').convert_alpha()
    sky = pgame.transform.scale(sky, (1920, 1080))

    # start_img = pygame.image.load('images/System/buttons/button2_standard.png').convert_alpha()
    # exit_img = pygame.image.load('images/System/buttons/button2_standard.png').convert_alpha()

    while menu_running:
        for event in pgame.event.get():
            if event.type == pgame.QUIT:
                pgame.quit()
                exit()
            if event.type == pygame_gui.UI_BUTTON_PRESSED:
                if event.ui_element == start_button:
                    menu_running = False
                    returnvalue = 'game'
                if event.ui_element == quit_button:
                    pgame.quit()
                    exit()
            keys = pgame.key.get_pressed()
            if keys[pgame.K_RETURN]:
                returnvalue = 'game'
                menu_running = not menu_running
            manager.process_events(event)

        screen.blit(header_m, 0, 0)
        manager.update(30)
        screen.blit(sky, (0, 0))
        manager.draw_ui(screen)
        pgame.display.update()
        clock.tick(30)
    return returnvalue
