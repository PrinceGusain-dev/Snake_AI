import torch
import torch.nn as nn
import torch.optim as optim

class Trainer:
    def __init__(self,model,target_model,lr=0.001,gamma=0.9):
        self.model=model
        self.target_model=target_model
        self.lr=lr
        self.gamma=gamma
        self.optimizer=optim.Adam(model.parameters(),lr)
        self.loss_fn=nn.MSELoss()
    
    def train_step(self,state,action,reward,next_state,done):
        state_tensor=torch.tensor(state,dtype=torch.float)
        next_state_tensor=torch.tensor(next_state,dtype=torch.float)
        action_tensor=torch.tensor(action,dtype=torch.long)
        reward_tensor=torch.tensor(reward,dtype=torch.float)
        done_tensor=torch.tensor(done,dtype=torch.bool)

        if len(state_tensor.shape)==1:
            state_tensor=state_tensor.unsqueeze(0)
            next_state_tensor=next_state_tensor.unsqueeze(0)
            action_tensor=action_tensor.unsqueeze(0)
            reward_tensor=reward_tensor.unsqueeze(0)
            done_tensor=done_tensor.unsqueeze(0)

        q_value=self.model(state_tensor)
        with torch.no_grad():
            next_q_value=self.target_model(next_state_tensor)
            target=q_value.clone().detach()
            for idx in range(len(done_tensor)):
                if done_tensor[idx]:
                    target[idx][action_tensor[idx]]=reward_tensor[idx]
                else:
                    target[idx][action_tensor[idx]]=reward_tensor[idx]+self.gamma*torch.max(next_q_value[idx])
        
        self.optimizer.zero_grad()   
        loss=self.loss_fn(q_value,target)
        loss.backward()
        self.optimizer.step()