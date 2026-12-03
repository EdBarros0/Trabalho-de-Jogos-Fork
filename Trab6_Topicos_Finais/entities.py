import math

import pygame

from pathfinding import a_star
from settings import DIRECTIONS, TILE
from tilemap import cell_center


class Entity:

    SPEED = 12
    SHADOW_OFFSET = 7

    def __init__(self, cell, sprite, shadow):
        self.cell = cell
        self.pos = list(cell)
        self.sprite = sprite
        self.shadow = shadow

    def update(self, dt):
        step = min(1, dt * self.SPEED)
        self.pos[0] += (self.cell[0] - self.pos[0]) * step
        self.pos[1] += (self.cell[1] - self.pos[1]) * step

    def image(self):
        return self.sprite

    def lift(self, elapsed):
        return 0

    def draw(self, surface, elapsed):
        x, y = self.pos[0] * TILE, self.pos[1] * TILE
        surface.blit(self.shadow, (x + 4, y + TILE - self.SHADOW_OFFSET))
        surface.blit(self.image(), (x, y - self.lift(elapsed) - 2))


class Duck(Entity):

    SPEED = 22
    MOVE_DELAY = 0.12

    def __init__(self, cell, sprite, shadow):
        super().__init__(cell, sprite, shadow)
        self.flipped = pygame.transform.flip(sprite, True, False)
        self.facing = 1
        self.move_timer = 0

    def update(self, dt):
        super().update(dt)
        self.move_timer -= dt

    def try_move(self, direction, tilemap):

        if self.move_timer > 0:
            return

        dx, dy = DIRECTIONS[direction]
        target = (self.cell[0] + dx, self.cell[1] + dy)

        if dx:
            self.facing = dx

        if target in tilemap.neighbors(self.cell):
            self.cell = target
            self.move_timer = self.MOVE_DELAY

    def moving(self):
        return abs(self.pos[0] - self.cell[0]) + abs(self.pos[1] - self.cell[1]) > 0.05

    def image(self):
        return self.sprite if self.facing < 0 else self.flipped

    def lift(self, elapsed):
        return abs(math.sin(elapsed * 18)) * 3 if self.moving() else 0


class Fox(Entity):

    def __init__(self, cell, sprite, shadow, color):
        super().__init__(cell, sprite, shadow)
        self.color = color
        self.path = []

    def chase(self, target, tilemap):

        self.path = a_star(self.cell, target, tilemap.neighbors)

        if len(self.path) > 1:
            self.cell = self.path[1]

    def draw_path(self, overlay):

        if len(self.path) < 2:
            return

        points = [cell_center(cell) for cell in self.path]
        pygame.draw.lines(overlay, (*self.color, 110), False, points, 5)

        for point in points[1:]:
            pygame.draw.circle(overlay, (*self.color, 200), point, 3)


class Bread(Entity):

    SHADOW_OFFSET = 9

    def lift(self, elapsed):
        return -math.sin(elapsed * 3 + self.cell[0] + self.cell[1]) * 2
