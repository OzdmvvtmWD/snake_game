import time
import pygame
from tile import TileMaker

class Snake:
    def __init__(self, x:int, y:int, snake_len:int, tile_size:int, tiles:dict):
        self._t = TileMaker()
        self._snake_len = snake_len
        self._tile_size = tile_size
        self._tiles = tiles
        self._make_snake(x, y, self._snake_len)
        self._directions = (-1, 0)

    def _make_snake(self, x, y, snake_len):
        self._snake_body = []

        self._snake_head = self._t.get_tile(x, y, self._tiles[0]['name'], self._tiles[0]['color'], self._tile_size)
        body = [self._t.get_tile(x + i * self._tile_size, y, self._tiles[0]['name'], self._tiles[0]['color'], self._tile_size) for i in range(snake_len)]

        self._snake_body.extend(body)
        self._snake_body.insert(0, self._snake_head) 


    def snake_update(self, is_grow: bool = False):
        head = self._snake_body[0]
        if self._directions != (0,0):
            dx, dy = self._directions
            self._snake_head = self._t.get_tile(
                head.x + dx * self._tile_size,
                head.y + dy * self._tile_size,
                self._tiles[0]['name'],
                self._tiles[0]['color'],
                self._tile_size
            )
        # for segment in self._snake_body[1:]:
        #     segment.tile_type._color = self._tiles[-1]['color']
        #     segment.tile_type._tile.fill(self._tiles[-1]['color'])
            
            self._snake_body.insert(0, self._snake_head) 

            if not is_grow:
                self._snake_body.pop() 

    def _move(self):
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_w] and self._directions != (0, 1):
            self._directions = (0, -1)
        if keys[pygame.K_s] and self._directions != (0, -1):
            self._directions = (0, 1)
        if keys[pygame.K_a] and self._directions != (1, 0):
            self._directions = (-1, 0)
        if keys[pygame.K_d] and self._directions != (-1, 0):
            self._directions = (1, 0)

    def update(self):
        self.snake_update()
        self._move()

    def snake_draw(self, screen: pygame.Surface):
        for segment in self._snake_body:
            segment.draw(screen)


    @property
    def head(self):
        return self._snake_body[0]

    @property
    def body(self):
        return self._snake_body


    @property
    def direction(self):
        return self._directions
