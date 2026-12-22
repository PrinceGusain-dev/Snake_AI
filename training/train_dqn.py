from environment.snake_env import SnakeEnv
from agent.agent import DQNAgent
from training.train import plot_scores
import torch

def train(iterations=1000):
    env=SnakeEnv()
    agent=DQNAgent()
    scores=[]
    best_score=0

    for i in range(iterations):
        state=env.reset()
        done=False
        score=0
        while not done:
            action=agent.get_action(state)
            next_state,reward,done,score=env.step(action)
            agent.train_short_memory(state,action,reward,next_state,done)
            agent.remember(state,action,reward,next_state,done)
            state=next_state
        agent.train_long_memory()
        agent.decay_epsilon()
        if (i+1)%10==0:
            agent.update_target_network()
        if score>best_score:
            best_score=score
            model_path="models/best_model.pth"
            torch.save(agent.model.state_dict(),model_path)
        scores.append(score)
        if (i+1)%100==0:
            print(f"Iteration: {i+1}, Score: {score}, Best Score: {best_score}, Epsilon: {agent.epsilon:.4f}")

    return scores
        
if __name__=="__main__":
    scores=train(iterations=1000)
    plot_scores(scores)
