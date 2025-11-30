import torch
from torch.utils.data import DataLoader
from model import SteeringCNN
from dataset_preprocess import CarlaDataset

dataset = CarlaDataset('data/')
loader = DataLoader(dataset, batch_size=32, shuffle=True)

model = SteeringCNN()
optim = torch.optim.Adam(model.parameters(), lr=1e-4)
loss_fn = torch.nn.MSELoss()

epochs = 20
for e in range(epochs):
    for img, steer in loader:
        pred = model(img)
        loss = loss_fn(pred, steer)
        optim.zero_grad()
        loss.backward()
        optim.step()
    print(f"Epoch {e+1}: {loss.item()}")

torch.save(model.state_dict(), 'model.pth')