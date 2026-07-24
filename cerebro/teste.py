import torch
from cerebrov1.brain import Cerebro

# mesmo vocab_size usado no treino (tem que bater com o treino)
vocab_size = 50000  # exemplo (ajusta igual ao seu train.py)

model = Cerebro(vocab_size)
model.load_state_dict(torch.load("model.pth"))
model.eval()

print("Cérebro carregado!")