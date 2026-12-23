FOOD=100
COLLISION=-100
MOVE=-0.1
CLOSER=1.0
FARTHER=-1.0
DANGER=-2.0
SAFE=0.5

def get_reward(ate_food,game_over,moved_closer=None,danger_ahead=None):
    if ate_food:
        return FOOD
    elif game_over:
        return COLLISION

    reward=MOVE
    if moved_closer is not None:
        reward+=CLOSER if moved_closer else FARTHER
    if danger_ahead is not None:
        reward+=DANGER if danger_ahead else SAFE
    return reward