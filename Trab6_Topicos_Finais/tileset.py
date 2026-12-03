import pygame

from settings import IMAGES, WEIGHTS


BASE_TILES = ["curve-dl", "curve-dr", "curve-ul", "curve-ur", "grass", "road", "street-h", "street-v"]

MERGED_TILES = {
    "cross": ("street-h", "street-v"),
    "t-up": ("curve-ul", "curve-ur"),
    "t-down": ("curve-dl", "curve-dr"),
    "t-left": ("curve-ul", "curve-dl"),
    "t-right": ("curve-ur", "curve-dr"),
}


class Tileset:

    def __init__(self):
        images = {name: self.load(name) for name in BASE_TILES}

        for name, (a, b) in MERGED_TILES.items():
            images[name] = self.merge(images[a], images[b])

        self.names = list(images)
        self.sockets = [self.read_sockets(images[name]) for name in self.names]
        self.weights = [WEIGHTS.get(name, 0.5) for name in self.names]

    def __len__(self):
        return len(self.names)

    def index(self, name):
        return self.names.index(name)

    @staticmethod
    def load(name):
        return pygame.image.load(IMAGES / "tiles" / f"{name}.png").convert_alpha()

    @staticmethod
    def merge(a, b):
        image = a.copy()
        image.blit(b, (0, 0), special_flags=pygame.BLEND_RGBA_MAX)
        return image

    @staticmethod
    def read_sockets(image):
        return [
            Tileset.is_street(image, 8, 0),
            Tileset.is_street(image, 15, 8),
            Tileset.is_street(image, 8, 15),
            Tileset.is_street(image, 0, 8),
        ]

    @staticmethod
    def is_street(image, x, y):
        return image.get_at((x, y)).r > 235
