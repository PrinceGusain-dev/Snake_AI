import pygame
from game.snake import Snake
from game.food import Food

class Game:
    def __init__(self,width=600,height=600,cell_size=20):
        self.width=width
        self.height=height
        self.cell_size=cell_size
        self.grid_width=width//cell_size
        self.grid_height=height//cell_size
        
        self.reset()

    def reset(self):
        self.snake=Snake()
        self.food=Food(self.grid_width,self.grid_height)
        self.food.spawn(self.snake.body)
        self.score=0
        self.game_over=False

    def update(self):
        if self.game_over:
            return
        self.snake.move()
        if self.snake.check_collision(self.grid_width,self.grid_height):
            self.game_over=True
            return
        if self.snake.get_head==self.food.position:
            self.snake.grow()
            self.score+=1
            self.food.spawn(self.snake.body)

    def draw_grid(self,surface):
        grid_color=(45,45,45)
        for x in range(0,self.width,self.cell_size):
            pygame.draw.line(surface,grid_color,(x,0),(x,self.height))
        for y in range(0,self.height,self.cell_size):
            pygame.draw.line(surface,grid_color,(0,y),(self.width,y))

    def draw(self,surface):
        self.draw_grid(surface)
        self.food.draw(surface,self.cell_size)
        self.snake.draw(surface,self.cell_size)