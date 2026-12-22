import pygame
import sys
import torch
from environment.snake_env import SnakeEnv
from agent.agent import DQNAgent

def watch_simulation():
    pygame.init()
    env=SnakeEnv()
    agent=DQNAgent()
    agent.model.load_state_dict(torch.load("models/best_model.pth"))
    agent.model.eval()
    agent.epsilon=0.0

    screen=pygame.display.set_mode((600,600))
    clock=pygame.time.Clock()
    
    state=env.reset()
    running=True
    while running:
        action=agent.get_action(state)
        state, reward, done, score = env.step(action)
        screen.fill((25,25,25))
        env.game.draw(screen)
        pygame.display.flip()
        clock.tick(15)
        if done:
            print(f"Score: {score}")
            state=env.reset()

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False
                pygame.quit()
                sys.exit()

if __name__=="__main__":
    watch_simulation()