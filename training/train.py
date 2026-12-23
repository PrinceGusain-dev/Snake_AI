from environment.snake_env import SnakeEnv
from agent.q_agent import QAgent
import matplotlib.pyplot as plt

def train(iterations=2000):
    env=SnakeEnv()
    agent=QAgent()
    scores=[]
    best_score=None
    for i in range(iterations):
        state=env.reset()
        done=False
        while not done:
            action=agent.get_action(state)
            next_state,reward,done,score=env.step(action)
            agent.update(state,action,reward,next_state,done)
            state=next_state
        score=env.game.score
        scores.append(score)
        if best_score==None or best_score<=score:
            best_score=score
        agent.decay_epsilon()
        if (i+1)%100==0:
            print(f"Progress:\nIteration: {i+1:>4}{'th':<2} | Average_Score={sum(scores)/len(scores):<7.4f} | Best_score: {best_score:<2} | Epsilon: {agent.epsilon:.5f}")
    
    return scores

def plot_scores(scores):
    mean = []
    running_total = 0
    for i, score in enumerate(scores):
        running_total += score
        mean.append(running_total / (i + 1))

    x = list(range(100, len(scores) + 1, 100))
    sampled_scores = scores[99::100]
    sampled_mean = mean[99::100]

    plt.scatter(x, sampled_scores, label='Score')
    plt.plot(x, sampled_mean, color='red', label='Mean Score')
    plt.xlabel('Iteration')
    plt.ylabel('Scores')
    plt.title('Training Progress')
    plt.xticks(x)
    plt.legend()
    plt.show()

if __name__=="__main__":
    scores=train()
    plot_scores(scores)