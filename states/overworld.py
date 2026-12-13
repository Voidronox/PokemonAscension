import pygame
from core.state_manager import State
from core.camera import Camera
from core.settings import (
    COLOR_OVERWORLD_BG, SCREEN_WIDTH, SCREEN_HEIGHT, TILE_SIZE,
    MAP_WIDTH, MAP_HEIGHT, KEY_UP, KEY_DOWN, KEY_LEFT, KEY_RIGHT, KEY_MENU,
)
from entities.sprite_objects import Player

class OverworldState(State):
    def __init__(self, manager):
        super().__init__(manager)
        self.player = Player(10 * TILE_SIZE, 8 * TILE_SIZE)
        self.camera = Camera(SCREEN_WIDTH, SCREEN_HEIGHT)

    def enter(self, **kwargs):
        # kwargs might carry e.g. which map + spawn point to load
        self.map_name = kwargs.get("map_name", "starting_town")
        print(f"[Overworld] entered: {self.map_name}")

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_b:
                # temporary test trigger — replace with real encounter logic
                from states.battle import BattleState
                self.manager.switch(BattleState(self.manager), enemy="wild_pokemon")
            elif event.key in KEY_MENU:
                from states.menu import MenuState
                self.manager.push(MenuState(self.manager))

    def update(self, dt):
        keys = pygame.key.get_pressed()
        dx, dy = 0, 0

        if any(keys[k] for k in KEY_UP):
            dy = -1
        elif any(keys[k] for k in KEY_DOWN):
            dy = 1
        elif any(keys[k] for k in KEY_LEFT):
            dx = -1
        elif any(keys[k] for k in KEY_RIGHT):
            dx = 1

        if dx or dy:
            self.player.try_move(dx, dy, [])

        self.player.update(dt)
        self.camera.update(dt, self.player, MAP_WIDTH, MAP_HEIGHT)

    def draw(self, surface):
        surface.fill(COLOR_OVERWORLD_BG)

        for x in range(int(-self.camera.x % TILE_SIZE), SCREEN_WIDTH, TILE_SIZE):
            pygame.draw.line(surface, (50, 140, 70), (x, 0), (x, SCREEN_HEIGHT))
        for y in range(int(-self.camera.y % TILE_SIZE), SCREEN_HEIGHT, TILE_SIZE):
            pygame.draw.line(surface, (50, 140, 70), (0, y), (SCREEN_WIDTH, y))

        self.player.draw(surface, self.camera)