from collections import deque
import random

class ReplayMemory:
    def __init__(self,max_size=100_000):
        self.max_size=max_size
        self.memory=deque(maxlen=max_size)
    
    def push(self,state,action,reward,next_state,done):
        self.memory.append((state,action,reward,next_state,done))

    def sample(self,batch_size):
        return random.sample(self.memory,batch_size)

    def __len__(self):
        return len(self.memory)