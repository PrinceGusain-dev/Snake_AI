import pygame
import sys
from game.game import Game

pygame.init()

WIDTH = 600
HEIGHT = 600
CELL_SIZE = 20
FPS = 10

BACKGROUND = (25, 25, 25)
GRID_COLOR = (45, 45, 45)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake AI")

clock = pygame.time.Clock()

game=Game(WIDTH,HEIGHT)

def draw_grid():
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(
            screen, GRID_COLOR,
            (x, 0), (x, HEIGHT)
        )

    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(
            screen, GRID_COLOR,
            (0, y), (WIDTH, y)
        )

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type==pygame.KEYDOWN:
            if event.key==pygame.K_UP:
                game.snake.change_direction((0,-1))
            elif event.key==pygame.K_DOWN:
                game.snake.change_direction((0,1))
            elif event.key==pygame.K_RIGHT:
                game.snake.change_direction((1,0))
            elif event.key==pygame.K_LEFT:
                game.snake.change_direction((-1,0))

    game.update()
    if game.game_over:
        print(f'Game Over!\nScore: {game.score}')
        running=False
        
    screen.fill(BACKGROUND)
    draw_grid()
    game.draw(screen)

    pygame.display.flip()

    clock.tick(FPS)

pygame.quit()
sys.exit()