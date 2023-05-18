import pygame
import System.main_Menu
import System.pause_Screen
import System.main_Game
import System.postGame_Summary
import System.options_Screen
import System.levelSelection_Screen

'#intializes the ground window and sets the first sceen'
pygame.init()
window = pygame.display.set_mode((1920, 1080))
game_State = 'menu'

'#Changes gamesceen depending on the returnvalue of the sceen classes in the System package'
while True:
    match game_State:
        case 'menu':
            game_State = System.main_Menu.main_menu(window, pygame)
        case 'pause':
            game_State = System.pause_Screen.pause_screen(window, pygame)
        case 'game':
            game = System.main_Game.Game(pygame, window, 1920, 1080, 1, 1200, 100, 10)
            game_State = game.run()
        case 'postGame':
            game_State = System.postGame_Summary.postGame_summary(window, pygame)
        case 'options':
            game_State = System.options_Screen.option_menu(window, pygame)
        case 'level_selection':
            game_State = System.levelSelection_Screen.levelSelection_screen(window, pygame)
        case '':
            print('No returnvalue of a scene')
