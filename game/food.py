import random
import pygame

class Food:
    def __init__(self,grid_width,grid_height):
        self.grid_width=grid_width
        self.grid_height=grid_height
        self.color='red'
        self.position=(0,0)
    
    def spawn(self,snake_body):
        while True:
            food=(random.randint(0,self.grid_width-1),random.randint(0,self.grid_height-1))
            if food not in snake_body:
                self.position=food
                break
    
    def draw(self,surface,cell_size):
        x,y=self.position
        x_p,y_p=x*cell_size,y*cell_size
        pygame.draw.rect(surface,self.color,(x_p,y_p,cell_size,cell_size))