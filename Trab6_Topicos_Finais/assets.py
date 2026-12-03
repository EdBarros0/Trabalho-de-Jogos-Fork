import math

import pygame

from settings import COLS, IMAGES, ROWS, TILE, WORLD_SIZE


def load_duck():
    image = pygame.image.load(IMAGES / "duck.png").convert_alpha()
    return pygame.transform.smoothscale(image.subsurface(image.get_bounding_rect()), (TILE, TILE))


def make_bread():

    image = pygame.Surface((64, 64), pygame.SRCALPHA)
    pygame.draw.ellipse(image, (120, 64, 24), (6, 20, 52, 30))
    pygame.draw.ellipse(image, (214, 146, 70), (9, 21, 46, 25))
    pygame.draw.ellipse(image, (242, 194, 112), (16, 24, 22, 8))

    for i in range(3):
        x = 20 + i * 11
        pygame.draw.line(image, (150, 86, 34), (x, 38), (x + 6, 28), 3)

    return pygame.transform.smoothscale(image, (TILE, TILE))


def make_fox():

    image = pygame.Surface((64, 64), pygame.SRCALPHA)
    outline = (60, 28, 14)
    orange = (232, 118, 38)
    head = [(8, 26), (32, 16), (56, 26), (52, 42), (32, 60), (12, 42)]

    for side in (1, -1):
        ear = [(32 + side * 22, 28), (32 + side * 17, 3), (32 + side * 4, 18)]
        inner = [(32 + side * 18, 24), (32 + side * 16, 10), (32 + side * 9, 19)]
        pygame.draw.polygon(image, orange, ear)
        pygame.draw.polygon(image, outline, ear, 2)
        pygame.draw.polygon(image, (90, 40, 20), inner)

    pygame.draw.polygon(image, orange, head)

    for side in (1, -1):
        cheek = [(32 + side * 23, 32), (32 + side * 8, 42), (32, 60), (32 + side * 16, 46)]
        pygame.draw.polygon(image, (250, 244, 232), cheek)

    pygame.draw.polygon(image, outline, head, 2)

    for side in (1, -1):
        pygame.draw.ellipse(image, (25, 20, 20), (32 + side * 10 - 3, 28, 7, 9))
        pygame.draw.circle(image, (255, 255, 255), (32 + side * 10 + 1, 30), 1)

    pygame.draw.circle(image, (25, 20, 20), (32, 55), 4)

    return pygame.transform.smoothscale(image, (TILE, TILE))


def make_shadow(width, height):

    image = pygame.Surface((width, height), pygame.SRCALPHA)
    pygame.draw.ellipse(image, (0, 0, 0, 70), image.get_rect())
    return image


def make_vignette():

    small = pygame.Surface((COLS * 2, ROWS * 2), pygame.SRCALPHA)
    half_w, half_h = small.get_width() / 2, small.get_height() / 2

    for y in range(small.get_height()):
        for x in range(small.get_width()):
            distance = math.hypot((x + 0.5 - half_w) / half_w, (y + 0.5 - half_h) / half_h)
            small.set_at((x, y), (0, 0, 20, int(max(0, distance - 0.6) * 220)))

    return pygame.transform.smoothscale(small, WORLD_SIZE)


class Sprites:

    def __init__(self):
        self.duck = load_duck()
        self.fox = make_fox()
        self.bread = make_bread()
        self.shadow = make_shadow(TILE - 8, 8)
        self.vignette = make_vignette()
        self.bread_icon = pygame.transform.smoothscale(self.bread, (26, 26))
        self.fox_icon = pygame.transform.smoothscale(self.fox, (26, 26))
