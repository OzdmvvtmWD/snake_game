import pygame
import random
from tile import TileMaker

class AppleManager:
    def __init__(self, grid_size: int, tile_size: int, tiles: list[dict], apples_count: int):
        self._t = TileMaker()
        self._grid_size = grid_size
        self._tile_size = tile_size
        self._tiles = tiles
        self._apples_count = apples_count
        self._apples = []

        self._generate_apples()

    def _generate_apple(self):
        x = random.randint(0, self._grid_size - 1)
        y = random.randint(0, self._grid_size - 1)
        tile = random.choice(self._tiles)
        apple_tile = self._t.get_tile(
            x * self._tile_size,
            y * self._tile_size,
            tile['name'],
            tile['color'],
            self._tile_size
        )
        self._apples.append(apple_tile)

    def _generate_apples(self):
        while len(self._apples) < self._apples_count:
            self._generate_apple()

    def update(self):
        while len(self._apples) < self._apples_count:
            self._generate_apple()

    def apples_draw(self, screen: pygame.Surface):
        for apple in self._apples:
            apple.draw(screen)

    @property
    def apples(self):
        return self._apples
    
    @apples.setter
    def apples(self, value):
        self._apples = value
