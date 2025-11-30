import torch
import torch.nn as nn

class SteeringCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv2d(1, 16, 5, stride=2), nn.ReLU(),
            nn.Conv2d(16, 32, 5, stride=2), nn.ReLU(),
            nn.Flatten(),
            nn.Linear(1568, 100), nn.ReLU(),
            nn.Linear(100, 1)
        )
    def forward(self, x):
        return self.net(x)