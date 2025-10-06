import pygame
import numpy as np
from tile import TileMaker

class Grid:
    def __init__(self, size: int, tile_size: int, tiles: dict):
        self._size = size
        self._tile_size = tile_size
        self._tiles = tiles
        self._t = TileMaker()

        self._grid = np.empty((size, size), dtype=object)
        self._build_grid()

    def _build_grid(self):
        for row in range(self._size):
            for col in range(self._size):
                tile_param = self._tiles[(row + col) % len(self._tiles)]
                self._grid[row, col] = self._t.get_tile(
                    x=row * self._tile_size,
                    y=col * self._tile_size,
                    name=tile_param['name'],
                    color=tile_param['color'],
                    tile_size=self._tile_size
                )

    def draw(self, screen: pygame.Surface):
        for row in range(self._size):
            for col in range(self._size):
                tile = self._grid[row, col]
                if tile:
                    tile.draw(screen)

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if value <= 0:
            raise ValueError("Size must be greater than 0")
        self._size = value

    @property
    def tile_size(self):
        return self._tile_size

    @tile_size.setter
    def tile_size(self, value):
        if value <= 0:
            raise ValueError("Tile size must be greater than 0")
        self._tile_size = value
