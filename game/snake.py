import pygame
class Snake:
    def __init__(self):
        self.body=[(10,10),(9,10),(8,10)]
        self.direction=(1,0)
        self.color='dark green'
        self.head_color='green'
        self.grow_pending=False

    @property
    def get_head(self):
        return self.body[0]

    def draw(self,surface,cell_size):
        for idx,ele in enumerate(self.body):
            x_p=ele[0]*cell_size
            y_p=ele[1]*cell_size
            color=self.head_color if idx==0 else self.color
            pygame.draw.rect(surface,color,(x_p,y_p,cell_size,cell_size))

    def move(self):
        x,y=self.get_head
        dx,dy=self.direction
        new_head=(x+dx,y+dy)
        self.body.insert(0,new_head)
        if self.grow_pending:
            self.grow_pending=False
        else:
            self.body.pop()
        
    def change_direction(self,new_direction):
        dx,dy=self.direction
        new_dx,new_dy=new_direction
        if(dx+new_dx,new_dy+dy)!=(0,0):
            self.direction=new_direction

    def grow(self):
        self.grow_pending=True
    
    def check_collision(self,grid_width,grid_height):
        x,y=self.get_head
        if x<0 or x>=grid_width or y<0 or y>=grid_height:
            return True
        if self.get_head in self.body[1:]:
            return True
        return False