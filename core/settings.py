import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

TILE_SIZE = 32
MAP_WIDTH = 40 * TILE_SIZE
MAP_HEIGHT = 30 * TILE_SIZE

COLOR_OVERWORLD_BG = (40, 120, 60)
COLOR_BATTLE_BG = (120, 40, 40)
COLOR_MENU_PANEL = (20, 20, 20)
COLOR_DIALOGUE_BOX = (10, 10, 10)

KEY_INTERACT = (pygame.K_e,)
KEY_MENU = (pygame.K_m, pygame.K_MENU)
KEY_CANCEL = (pygame.K_ESCAPE,)
KEY_UP = (pygame.K_w, pygame.K_UP)
KEY_DOWN = (pygame.K_s, pygame.K_DOWN)
KEY_LEFT = (pygame.K_a, pygame.K_LEFT)
KEY_RIGHT = (pygame.K_d, pygame.K_RIGHT)