import random

import pygame

from assets import Sprites
from entities import Bread, Duck, Fox
from hud import Hud, Popup
from map_renderer import MapRenderer
from pathfinding import heuristic, reachable
from settings import (
    COLS, FOX_COLORS, HUD, MAX_FOXES, MIN_REACHABLE, ROWS, SCREEN_SIZE, WORLD_SIZE,
)
from tilemap import TileMap, cell_center
from tileset import Tileset
from wfc import WaveFunctionCollapse


KEY_DIRECTIONS = [
    (pygame.K_w, pygame.K_UP),
    (pygame.K_d, pygame.K_RIGHT),
    (pygame.K_s, pygame.K_DOWN),
    (pygame.K_a, pygame.K_LEFT),
]


class Game:

    def __init__(self):

        pygame.init()
        self.screen = pygame.display.set_mode(SCREEN_SIZE)
        pygame.display.set_caption("Trab6 - WFC + A*")
        self.clock = pygame.time.Clock()

        self.world = pygame.Surface(WORLD_SIZE)
        self.overlay = pygame.Surface(WORLD_SIZE, pygame.SRCALPHA)

        self.sprites = Sprites()
        self.hud = Hud(self.sprites)
        self.tileset = Tileset()
        self.wfc = WaveFunctionCollapse(self.tileset, COLS, ROWS)

        self.show_paths = True
        self.running = True
        self.elapsed = 0
        self.fox_timer = 0
        self.popups = []

        self.new_game()

    def new_game(self):

        self.level = 1
        self.score = 0
        self.game_over = False

        self.new_level()

    def new_level(self):

        start = (COLS // 2, ROWS // 2)

        while True:

            grid = self.wfc.generate(start, self.tileset.index("cross"))

            if grid is None:
                continue

            self.tilemap = TileMap(grid, self.tileset)
            cells = list(reachable(start, self.tilemap.neighbors))

            if len(cells) >= MIN_REACHABLE:
                break

        self.map_surface = MapRenderer(self.tilemap).render()

        far = [cell for cell in cells if heuristic(cell, start) > 10]
        near = [cell for cell in cells if heuristic(cell, start) > 2]

        self.duck = Duck(start, self.sprites.duck, self.sprites.shadow)

        self.foxes = [
            Fox(cell, self.sprites.fox, self.sprites.shadow, FOX_COLORS[i % len(FOX_COLORS)])
            for i, cell in enumerate(random.sample(far, min(self.level, MAX_FOXES, len(far))))
        ]

        self.breads = [
            Bread(cell, self.sprites.bread, self.sprites.shadow)
            for cell in random.sample(near, min(4 + self.level, len(near)))
        ]

        self.banner = 1.6

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    self.running = False

                if event.key == pygame.K_p:
                    self.show_paths = not self.show_paths

                if event.key == pygame.K_r and self.game_over:
                    self.new_game()

    def read_direction(self):

        keys = pygame.key.get_pressed()

        for direction, (key, arrow) in enumerate(KEY_DIRECTIONS):
            if keys[key] or keys[arrow]:
                return direction

        return None

    def danger(self):
        return min([heuristic(fox.cell, self.duck.cell) for fox in self.foxes], default=99)

    def update(self, dt):

        self.elapsed += dt
        self.banner -= dt

        if not self.game_over:

            self.fox_timer -= dt

            direction = self.read_direction()

            if direction is not None:
                self.duck.try_move(direction, self.tilemap)

            for bread in self.breads:
                if bread.cell == self.duck.cell:
                    self.breads.remove(bread)
                    self.score += 10
                    self.popups.append(Popup("+10", cell_center(self.duck.cell), self.hud.small_font))
                    break

            if self.fox_timer <= 0:

                self.fox_timer = max(0.15, 0.4 - 0.03 * self.level)

                for fox in self.foxes:
                    fox.chase(self.duck.cell, self.tilemap)

            if any(fox.cell == self.duck.cell for fox in self.foxes):
                self.game_over = True

            if not self.breads:
                self.level += 1
                self.new_level()

        for entity in [self.duck, *self.foxes]:
            entity.update(dt)

        for popup in self.popups:
            popup.update(dt)

        self.popups = [popup for popup in self.popups if popup.alive()]

    def draw(self):

        self.world.blit(self.map_surface, (0, 0))

        if self.show_paths:
            self.overlay.fill((0, 0, 0, 0))
            for fox in self.foxes:
                fox.draw_path(self.overlay)
            self.world.blit(self.overlay, (0, 0))

        for entity in [*self.breads, *self.foxes, self.duck]:
            entity.draw(self.world, self.elapsed)

        for popup in self.popups:
            popup.draw(self.world)

        self.world.blit(self.sprites.vignette, (0, 0))

        if self.game_over:
            self.hud.draw_game_over(self.world, self.level, self.score)
        else:
            self.hud.draw_danger(self.world, self.danger(), self.elapsed)
            self.hud.draw_banner(self.world, self.level, self.banner)

        self.screen.blit(self.world, (0, HUD))
        self.hud.draw_bar(self.screen, self.level, self.score, len(self.breads), len(self.foxes), self.show_paths)

        pygame.display.flip()

    def run(self):

        while self.running:
            dt = self.clock.tick(60) / 1000
            self.handle_events()
            self.update(dt)
            self.draw()

        pygame.quit()
