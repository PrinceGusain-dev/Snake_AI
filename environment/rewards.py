FOOD=100
COLLISION=-100
MOVE=-0.1

def get_reward(ate_food,game_over):
    if ate_food:
        return FOOD
    elif game_over:
        return COLLISION
    return MOVE