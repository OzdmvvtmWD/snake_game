import pygame
from CONFIG import *
from grid import Grid
from snake import Snake
from apple import AppleManager
from game_rules import GameRules

pygame.init()
screen = pygame.display.set_mode(SCREEN_SIZE)
clock = pygame.time.Clock()
running = True

grid_g = Grid(GRID_SIZE,TILE_SIZE,GRID_TILES)
snake_g = Snake(SNAKE_START_POSITIONS[0],SNAKE_START_POSITIONS[1],SNAKE_START_LEN,TILE_SIZE,SNAKE_TILES)
apples_g = AppleManager(GRID_SIZE,TILE_SIZE,APPLE_TILES,APPLES)
game_rules_g = GameRules()

while running:
    keys = pygame.key.get_pressed()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    screen.fill('black')
    grid_g.draw(screen)

    snake_g.update()
    apples_g.update()
    game_rules_g.update(screen,grid_g,snake_g,apples_g)
    game_rules_g.mechanic()
    running = not game_rules_g.is_game_over()
    
    apples_g.apples_draw(screen)
    snake_g.snake_draw(screen)
    

    pygame.display.flip()

    clock.tick(FPS)  

pygame.quit()