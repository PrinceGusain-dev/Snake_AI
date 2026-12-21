import torch.nn as nn
import torch.nn.functional as func

class LinearQnet(nn.Module):
    def __init__(self,input_size=11,hidden_size=256,output_size=3):
        super().__init__()
        self.layer_stack=nn.Sequential(
            nn.Linear(input_size,hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size,output_size))
    
    def forward(self,x):
        return self.layer_stack(x)
    