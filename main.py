import pygame
import System.main_Menu
import System.pause_Screen
import System.main_Game
import System.postGame_Summary
import System.options_Screen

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
            game_State = System.main_Game.main_game(window, pygame, 1, 2000)
        case 'postGame':
            game_State = System.postGame_Summary.postGame_summary(window, pygame)
        case 'options':
            game_State = System.options_Screen.option_menu(window, pygame)
        case '':
            print('No returnvalue of a scene')

