import random

from settings import DIRECTIONS


class WaveFunctionCollapse:

    def __init__(self, tileset, cols, rows):
        self.tileset = tileset
        self.cols = cols
        self.rows = rows

    def inside(self, x, y):
        return 0 <= x < self.cols and 0 <= y < self.rows

    def generate(self, start, start_tile):

        sockets = self.tileset.sockets
        wave = [[set(range(len(self.tileset))) for x in range(self.cols)] for y in range(self.rows)]

        for y in range(self.rows):
            for x in range(self.cols):
                for direction, (dx, dy) in enumerate(DIRECTIONS):
                    if not self.inside(x + dx, y + dy):
                        wave[y][x] = {tile for tile in wave[y][x] if not sockets[tile][direction]}

        wave[start[1]][start[0]] = {start_tile}

        if not self.propagate(wave, [(x, y) for y in range(self.rows) for x in range(self.cols)]):
            return None

        while True:

            candidates = [
                (len(wave[y][x]), x, y)
                for y in range(self.rows)
                for x in range(self.cols)
                if len(wave[y][x]) > 1
            ]

            if not candidates:
                return [[next(iter(cell)) for cell in row] for row in wave]

            min_entropy = min(item[0] for item in candidates)

            _, x, y = random.choice([item for item in candidates if item[0] == min_entropy])

            options = list(wave[y][x])
            chosen = random.choices(options, [self.tileset.weights[tile] for tile in options])[0]

            wave[y][x] = {chosen}

            if not self.propagate(wave, [(x, y)]):
                return None

    def propagate(self, wave, stack):

        sockets = self.tileset.sockets

        while stack:

            x, y = stack.pop()

            for direction, (dx, dy) in enumerate(DIRECTIONS):

                nx = x + dx
                ny = y + dy

                if not self.inside(nx, ny):
                    continue

                opposite = (direction + 2) % 4

                allowed = {
                    tile for tile in wave[ny][nx]
                    if any(sockets[tile][opposite] == sockets[current][direction] for current in wave[y][x])
                }

                if allowed != wave[ny][nx]:

                    if not allowed:
                        return False

                    wave[ny][nx] = allowed
                    stack.append((nx, ny))

        return True
