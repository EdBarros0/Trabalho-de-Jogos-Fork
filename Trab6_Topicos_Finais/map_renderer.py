import random

import pygame

from settings import (
    BUSH, BUSH_DARK, BUSH_LIGHT, COLS, DIRECTIONS, GRASS, GRASS_ALT, GRASS_DARK, GRASS_LIGHT,
    PATH, PATH_EDGE, PEBBLE, ROWS, TILE, WATER, WATER_EDGE, WATER_LIGHT, WORLD_SIZE,
)
from tilemap import cell_center


FLOWER_COLORS = [(255, 255, 255), (255, 220, 80), (240, 130, 170), (170, 150, 255)]


class MapRenderer:

    def __init__(self, tilemap):
        self.tilemap = tilemap

    def cells(self):
        return [(x, y) for y in range(ROWS) for x in range(COLS)]

    def render(self):

        surface = pygame.Surface(WORLD_SIZE)
        surface.fill(GRASS)

        for x, y in self.cells():
            self.draw_grass(surface, x, y)

        for edge, radius, color in [(3, 10, WATER_EDGE), (6, 7, WATER)]:
            for x, y in self.cells():
                if self.tilemap.is_pond(x, y):
                    self.draw_pond(surface, x, y, edge, radius, color)

        for half, color in [(9, PATH_EDGE), (7, PATH)]:
            for x, y in self.cells():
                if self.tilemap.is_street(x, y):
                    self.draw_street(surface, x, y, half, color)

        for x, y in self.cells():

            name = self.tilemap.name(x, y)

            if name == "road":
                self.draw_water_details(surface, x, y)
            elif name == "grass":
                self.draw_decoration(surface, x, y)
            else:
                self.draw_pebbles(surface, x, y)

        return surface

    def draw_grass(self, surface, x, y):

        if (x + y) % 2:
            surface.fill(GRASS_ALT, (x * TILE, y * TILE, TILE, TILE))

        for i in range(5):
            bx = x * TILE + random.randint(2, TILE - 3)
            by = y * TILE + random.randint(4, TILE - 2)
            color = random.choice([GRASS_DARK, GRASS_LIGHT])
            pygame.draw.line(surface, color, (bx, by), (bx + random.choice([-1, 0, 1]), by - 3))

    def draw_pond(self, surface, x, y, edge, radius, color):

        up, right, down, left = [self.tilemap.is_pond(x + dx, y + dy) for dx, dy in DIRECTIONS]

        x0 = x * TILE + (0 if left else edge)
        y0 = y * TILE + (0 if up else edge)
        x1 = (x + 1) * TILE - (0 if right else edge)
        y1 = (y + 1) * TILE - (0 if down else edge)

        pygame.draw.rect(
            surface, color, (x0, y0, x1 - x0, y1 - y0),
            border_top_left_radius=0 if up or left else radius,
            border_top_right_radius=0 if up or right else radius,
            border_bottom_left_radius=0 if down or left else radius,
            border_bottom_right_radius=0 if down or right else radius,
        )

    def draw_street(self, surface, x, y, half, color):

        cx, cy = cell_center((x, y))
        pygame.draw.circle(surface, color, (cx, cy), half)

        for direction, (dx, dy) in enumerate(DIRECTIONS):

            if not self.tilemap.sockets(x, y)[direction]:
                continue

            if dx:
                left = cx if dx > 0 else x * TILE
                pygame.draw.rect(surface, color, (left, cy - half, TILE // 2, half * 2))
            else:
                top = cy if dy > 0 else y * TILE
                pygame.draw.rect(surface, color, (cx - half, top, half * 2, TILE // 2))

    def draw_water_details(self, surface, x, y):

        wx = x * TILE + random.randint(9, TILE - 16)
        wy = y * TILE + random.randint(9, TILE - 9)
        pygame.draw.line(surface, WATER_LIGHT, (wx, wy), (wx + 6, wy), 2)

        if random.random() < 0.3:
            lx = x * TILE + random.randint(10, TILE - 10)
            ly = y * TILE + random.randint(10, TILE - 10)
            pygame.draw.circle(surface, (70, 150, 70), (lx, ly), 5)
            pygame.draw.polygon(surface, WATER, [(lx, ly), (lx + 6, ly - 3), (lx + 6, ly + 2)])

    def draw_decoration(self, surface, x, y):

        chance = random.random()

        if chance < 0.1:
            self.draw_bush(surface, x, y)
        elif chance < 0.3:
            self.draw_flowers(surface, x, y)

    def draw_bush(self, surface, x, y):

        cx, cy = cell_center((x, y))
        pygame.draw.ellipse(surface, GRASS_DARK, (cx - 12, cy + 4, 24, 9))

        for ox, oy in [(-6, 1), (6, 1), (0, -5)]:
            pygame.draw.circle(surface, BUSH_DARK, (cx + ox, cy + oy), 8)

        for ox, oy in [(-6, 0), (6, 0), (0, -6)]:
            pygame.draw.circle(surface, BUSH, (cx + ox, cy + oy), 6)

        for ox, oy in [(-7, -2), (4, -2), (-2, -9)]:
            pygame.draw.circle(surface, BUSH_LIGHT, (cx + ox, cy + oy), 2)

    def draw_flowers(self, surface, x, y):

        for i in range(random.randint(1, 3)):

            fx = x * TILE + random.randint(6, TILE - 7)
            fy = y * TILE + random.randint(6, TILE - 7)
            color = random.choice(FLOWER_COLORS)

            for dx, dy in DIRECTIONS:
                pygame.draw.circle(surface, color, (fx + dx * 2, fy + dy * 2), 2)

            pygame.draw.circle(surface, (250, 190, 40), (fx, fy), 1)

    def draw_pebbles(self, surface, x, y):

        for i in range(4):
            px = x * TILE + random.randint(4, TILE - 5)
            py = y * TILE + random.randint(4, TILE - 5)
            if surface.get_at((px, py))[:3] == PATH:
                surface.fill(PEBBLE, (px, py, 2, 2))
