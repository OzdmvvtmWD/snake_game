import pygame

class TileType:
    def __init__(self, name: str, color: tuple[int, int, int], tile_size:int):
        self._name = name
        self._color = color
        self._tile = pygame.Surface((tile_size, tile_size))
        self._tile.fill(color)

    @property
    def name(self):
        return self._name

    @property
    def color(self):
        return self._color
    
    @property
    def tile(self):
        return self._tile


class TileFactory:
    _tile_types: list[TileType] = []

    @classmethod
    def get_tile_type(cls, name: str, color: tuple[int, int, int], tile_size:int ) -> TileType:
        # print(len(cls._tile_types))
        for tile_type in cls._tile_types:
            if tile_type.name == name and tile_type.color == color:
                return tile_type
        tile = TileType(name, color, tile_size)
        cls._tile_types.append(tile)
        return tile

 
class Tile:
    def __init__(self, x: int, y: int, tile_type):
        self._x = x
        self._y = y
        self._tile_type = tile_type

    @property
    def x(self) -> int:
        return self._x

    @x.setter
    def x(self, value: int):
        self._x = value

    @property
    def y(self) -> int:
        return self._y

    @y.setter
    def y(self, value: int):
        self._y = value
        
    @property
    def tile_type(self):
        return self._tile_type

    def draw(self, screen: pygame.Surface):
        screen.blit(self.tile_type.tile, (self.x, self.y))


class TileMaker:
    def __init__(self):
        pass

    def get_tile(self, x: int, y: int, name: str, color: tuple[int, int, int], tile_size:int):
        type_tile = TileFactory.get_tile_type(name, color, tile_size)
        tile = Tile(x,y,type_tile)
        return tile