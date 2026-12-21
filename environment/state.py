def is_danger(game,point):
    x,y=point
    if x>=game.grid_width or x<0 or y<0 or y>=game.grid_height:
        return True
    if (x,y) in game.snake.body[1:]:
        return True
    return False
        
def get_state(game):
    dx,dy =game.snake.direction
    x,y=game.snake.get_head
    food_x,food_y=game.food.position

    danger_straight=int(is_danger(game,(x+dx,y+dy)))
    danger_right=int(is_danger(game,(x-dy,y+dx)))
    danger_left=int(is_danger(game,(x+dy,y-dx)))

    food_up=int(food_y<y)
    food_down=int(food_y>y)
    food_right=int(food_x>x)
    food_left=int(food_x<x)

    moving_up=int(dy==-1)
    moving_down=int(dy==1)
    moving_right=int(dx==1)
    moving_left=int(dx==-1)

    return (danger_straight,danger_right,danger_left,food_up,food_down,food_right,food_left,moving_up,moving_down,moving_right,moving_left)
