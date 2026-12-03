from settings import COLS, DIRECTIONS, ROWS, TILE


def cell_center(cell):
    return (cell[0] * TILE + TILE // 2, cell[1] * TILE + TILE // 2)


class TileMap:

    def __init__(self, grid, tileset):
        self.grid = grid
        self.tileset = tileset

    def inside(self, x, y):
        return 0 <= x < COLS and 0 <= y < ROWS

    def name(self, x, y):
        return self.tileset.names[self.grid[y][x]]

    def sockets(self, x, y):
        return self.tileset.sockets[self.grid[y][x]]

    def is_pond(self, x, y):
        return self.inside(x, y) and self.name(x, y) == "road"

    def is_street(self, x, y):
        return any(self.sockets(x, y))

    def neighbors(self, cell):

        x, y = cell

        return [
            (x + dx, y + dy)
            for direction, (dx, dy) in enumerate(DIRECTIONS)
            if self.sockets(x, y)[direction]
        ]
