import pygame

class GameRules:
    def __init__(self):
        self._screen = None
        self._snake = None
        self._snake_head = None
        self._snake_head_rect = None
        self._apples_g = None

    def update(self, screen, grid_g, snake_g, apples_g):
        self._screen = screen
        self._snake = snake_g
        self._snake_head = self._snake.body[0]
        self._snake_head_rect = self._snake_head.tile_type.tile.get_rect(
            topleft=(self._snake_head.x, self._snake_head.y)
        )
        self._apples_g = apples_g

    def is_game_over(self):
        if not self._screen.get_rect().contains(self._snake_head_rect):
            return True

        for segment in self._snake.body[2:]:
            segment_rect = segment.tile_type.tile.get_rect(topleft=(segment.x, segment.y))
            if self._snake_head_rect.colliderect(segment_rect):
                return True

        return False

    def mechanic(self):
        new_apples = []
        for apple in self._apples_g.apples:
            apple_rect = apple.tile_type.tile.get_rect(topleft=(apple.x, apple.y))
            if self._snake_head_rect.colliderect(apple_rect):
                self._snake.snake_update(is_grow=True)
            else:
                new_apples.append(apple)
        self._apples_g.apples = new_apples
