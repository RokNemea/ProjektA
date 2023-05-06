import pygame
import pygame_gui
from Entities.Player import Player
from Entities.Obstacle import Obstacle

pygame.init()

manager = pygame_gui.UIManager((1920, 1080))
start_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((350, 275), (100, 50)),
                                            text='Start',
                                            manager=manager)
quit_button = pygame_gui.elements.UIButton(relative_rect=pygame.Rect((750, 275), (100, 50)),
                                           text='Quit',
                                           manager=manager)

# image_editable = ImageDraw.Draw(Image.open('...images/System/Header/Header_M.png'))
# image_editable.text((15, 15), game_name, (237, 230, 211))
scroll = 0
bg_images = []


def draw_bg(screen, pgame):
    global scroll

    bg_width = bg_images[3].get_width()
    speed = 1
    for x in range(50):
        moon_pos = -x ** 1.2 * bg_width + 200 + scroll * speed * 0.1
        screen.blit(bg_images[0], ((x * bg_width), 0))
        screen.blit(bg_images[1], ((moon_pos + 2500), 114.75))
        screen.blit(bg_images[3], ((x * bg_width - scroll * speed * 0.35), 162))
        screen.blit(bg_images[2], ((x * bg_width - scroll * speed * 0.2), 0))
        screen.blit(bg_images[4], ((x * bg_width - scroll * speed * 0.5), 426))
        screen.blit(bg_images[5], ((x * bg_width - scroll * speed * 0.75), 595))
        screen.blit(bg_images[6], ((x * bg_width - scroll * speed), 608))


def main_menu(screen, pgame):
    global scroll
    scroll = 0
    bg_image = pgame.image.load(f"images/System/mainmenu_background/background_1.png").convert_alpha()
    bg_image = pgame.transform.scale(bg_image, (screen.get_width(), screen.get_height()))
    bg_images.append(bg_image)
    for i in range(2, 8):
        bg_image = pgame.image.load(f"images/System/mainmenu_background/background_{i}.png").convert_alpha()
        bg_image = pgame.transform.scale(bg_image, (bg_image.get_width() * 6.75, bg_image.get_height() * 6.75))
        bg_images.append(bg_image)

    sprite = pgame.sprite.Sprite()

    returnvalue = ''
    menu_running = True

    # Combining Sprites the Header and the Text

    font = pgame.font.Font('font/Ancient_Font.ttf', 75)
    game_name = 'Project A: Secret of the Names'
    game_name_renderd = font.render(game_name, True, (0, 0, 0))
    header_m = pgame.image.load('images/System/Header/Header_M.png').convert_alpha()

    w, h = font.size(game_name)

    header_m = pgame.transform.scale(header_m, (w + 200, h + 100))
    group = pgame.sprite.Group()
    group.add(sprite)
    sprite.image = header_m
    sprite.rect = header_m.get_rect()
    sprite.image.blit(game_name_renderd, sprite.rect.move(105, 55))

    clock = pgame.time.Clock()

    # start_img = pygame.image.load('images/System/buttons/button2_standard.png').convert_alpha()
    # exit_img = pygame.image.load('images/System/buttons/button2_standard.png').convert_alpha()
    menu_running_times = 0
    while menu_running:
        # Background
        draw_bg(screen, pgame)
        scroll += 5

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
        manager.update(30)
        screen.blit(header_m, (0, 0))
        manager.draw_ui(screen)
        pgame.display.update()
        clock.tick(30)
    return returnvalue
