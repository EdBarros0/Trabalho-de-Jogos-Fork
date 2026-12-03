from pathlib import Path


ROOT = Path(__file__).parent
IMAGES = ROOT / "images"

TILE = 32
COLS = 24
ROWS = 18
HUD = 48
WORLD_SIZE = (COLS * TILE, ROWS * TILE)
SCREEN_SIZE = (COLS * TILE, ROWS * TILE + HUD)

DIRECTIONS = [(0, -1), (1, 0), (0, 1), (-1, 0)]

WEIGHTS = {
    "grass": 6,
    "road": 1,
    "street-h": 2,
    "street-v": 2,
    "cross": 0.4,
}

MIN_REACHABLE = 80
MAX_FOXES = 4

GRASS = (104, 170, 76)
GRASS_ALT = (99, 164, 72)
GRASS_DARK = (82, 144, 60)
GRASS_LIGHT = (136, 198, 100)
PATH = (228, 204, 152)
PATH_EDGE = (170, 138, 94)
PEBBLE = (196, 170, 120)
WATER = (78, 158, 206)
WATER_EDGE = (52, 108, 156)
WATER_LIGHT = (150, 206, 236)
BUSH_DARK = (44, 104, 50)
BUSH = (62, 136, 62)
BUSH_LIGHT = (100, 174, 86)
HUD_COLOR = (34, 38, 48)
HUD_LINE = (70, 78, 96)
GOLD = (255, 214, 90)
WHITE = (255, 255, 255)
FOX_COLORS = [(255, 90, 70), (255, 170, 40), (230, 90, 210), (90, 200, 255)]
