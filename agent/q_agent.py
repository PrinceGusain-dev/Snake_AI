import random

class QAgent:
    def __init__(self,lr=0.1,gamma=0.9,epsilon=1.0,epsilon_min=0.01,epsilon_decay=0.997):
        self.lr=lr
        self.gamma=gamma
        self.epsilon=epsilon
        self.epsilon_min=epsilon_min
        self.epsilon_decay=epsilon_decay
        self.q_table={}

    def get_action(self,state):
        if random.random()<self.epsilon:
            return random.randint(0,2)
        if state not in self.q_table:
            self.q_table[state]=[0.0,0.0,0.0]
        return self.q_table[state].index(max(self.q_table[state]))

    def update(self,state,action,reward,next_state,done):
        if state not in self.q_table:
            self.q_table[state]=[0.0,0.0,0.0]
        if next_state not in self.q_table:
            self.q_table[next_state]=[0.0,0.0,0.0]
        q=reward if done else reward+self.gamma*max(self.q_table[next_state])
        old_q=self.q_table[state][action]
        self.q_table[state][action]=old_q+self.lr*(q-old_q)

    def decay_epsilon(self):
        if self.epsilon*self.epsilon_decay>=self.epsilon_min:
            self.epsilon*=self.epsilon_decay
