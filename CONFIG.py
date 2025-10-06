TILE_SIZE = 32
GRID_SIZE = 25
SCREEN_SIZE = (TILE_SIZE * GRID_SIZE, TILE_SIZE * GRID_SIZE)
FPS = 10

SNAKE_START_POSITIONS = (512,512)
SNAKE_START_LEN = 3 #minimal is 2
APPLES = 5

GRID_TILES = [
    {'name': 'light_tile', 'color': (144, 238, 144)},
    {'name': 'dark_tile',  'color': (0, 100, 0)}
]

SNAKE_TILES = [
    {'name': 'snake_head', 'color': (0, 0, 255)},  
    {'name': 'snake_body', 'color': (0, 100, 255)},     
]

APPLE_TILES = [
    {'name': 'apple_1', 'color': (255, 0, 0)},       
    {'name': 'apple_2', 'color': (200, 0, 0)},       
    {'name': 'apple_3', 'color': (255, 50, 50)},     
    {'name': 'apple_4', 'color': (180, 0, 0)},       
    {'name': 'apple_5', 'color': (220, 20, 60)},     
]
