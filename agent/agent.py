import torch
import random
from agent.trainer import Trainer
from agent.model import LinearQnet
from agent.memory import ReplayMemory

class DQNAgent:
    def __init__(self,lr=0.001,gamma=0.9,epsilon=1.0,epsilon_min=0.01,epsilon_decay=0.995,batch_size=64):
        self.lr=lr
        self.gamma=gamma
        self.epsilon=epsilon
        self.epsilon_min=epsilon_min
        self.epsilon_decay=epsilon_decay
        self.batch_size=batch_size
        self.model=LinearQnet()
        self.target_model=LinearQnet()
        self.ReplayMemory=ReplayMemory()
        self.Trainer=Trainer(self.model,self.target_model,self.lr,self.gamma)

        self.update_target_network()

    def get_action(self,state):
        if random.random()<=self.epsilon:
            return random.randint(0,2)
        else:
            state_tensor=torch.tensor(state,dtype=torch.float).unsqueeze(0)
            with torch.no_grad():
                q_values=self.model(state_tensor)
            return torch.argmax(q_values).item()

    def remember(self,state,action,reward,next_state,done):
        self.ReplayMemory.push(state,action,reward,next_state,done)

    def train_long_memory(self):
        if not self.ReplayMemory:
            return
        
        if len(self.ReplayMemory)<self.batch_size:
            mini_batch=self.ReplayMemory.sample(len(self.ReplayMemory))
        else:
            mini_batch=self.ReplayMemory.sample(self.batch_size)
        
        states,actions,rewards,next_states,dones=zip(*mini_batch)
        self.Trainer.train_step(states,actions,rewards,next_states,dones)

    def train_short_memory(self,state,action,reward,next_state,done):
        self.Trainer.train_step(state,action,reward,next_state,done)

    def update_target_network(self):
        self.target_model.load_state_dict(self.model.state_dict())

    def decay_epsilon(self):
        if self.epsilon*self.epsilon_decay>self.epsilon_min:
            self.epsilon*=self.epsilon_decay