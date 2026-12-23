from game.game import Game
from environment.rewards import get_reward
from environment.state import get_state,is_danger

class SnakeEnv:
    def __init__(self,width=600,height=600,cell_size=20):
        self.width=width
        self.height=height
        self.cell_size=cell_size
        self.game=Game(width,height,cell_size)
        self.frame_iteration=0

    def reset(self):
        self.game.reset()
        self.frame_iteration=0
        return get_state(self.game)

    def step(self,action):
        self.frame_iteration+=1

        dx,dy=self.game.snake.direction
        if action==1:
            self.game.snake.change_direction((-dy,dx))
        elif action==2:
            self.game.snake.change_direction((dy,-dx))

        hx,hy=self.game.snake.get_head
        fx,fy=self.game.food.position
        old_dist=abs(hx-fx)+abs(hy-fy)

        prev_score=self.game.score
        self.game.update()
        new_score=self.game.score
        if prev_score==new_score:
            ate_food=False
        else:
            ate_food=True
        if self.frame_iteration>100*len(self.game.snake.body):
            self.game.game_over=True

        nhx,nhy=self.game.snake.get_head
        new_dist=abs(nhx-fx)+abs(nhy-fy)
        moved_closer=new_dist<old_dist
        cur_dx,cur_dy=self.game.snake.direction
        danger_ahead=is_danger(self.game,(nhx+cur_dx,nhy+cur_dy))

        reward=get_reward(ate_food,self.game.game_over,moved_closer,danger_ahead)
        next_state=get_state(self.game)

        return (next_state,reward,self.game.game_over,self.game.score)
        