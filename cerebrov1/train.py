import torch
import torch.nn as nn
import torch.optim as optim
from datasets import load_dataset
import json
import os
import random

from cerebrov1.brain import Cerebro

# =========================
# CONFIG
# =========================
VOCAB_PATH = "vocab.json"
CHECKPOINT = "checkpoint.pth"

MAX_TEXTS = 4000
SEQ_LEN = 30
BATCH_SIZE = 256
STEPS_PER_EPOCH = 1000
PRINT_EVERY = 100

LR = 0.001
EPOCHS = 999999  # treino infinito controlado por você

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# =========================
# VOCAB FIXO
# =========================
print("🧠 carregando vocab...")

with open(VOCAB_PATH, "r", encoding="utf-8") as f:
    vocab = json.load(f)

vocab_size = len(vocab)

# =========================
# DATASET
# =========================
print("📥 carregando dados...")

dataset = load_dataset("wikimedia/wikipedia", "20231101.pt", split="train")
texts = [dataset[i]["text"].lower() for i in range(MAX_TEXTS)]
random.shuffle(texts)

# =========================
# MODEL
# =========================
model = Cerebro(vocab_size).to(device)

optimizer = optim.Adam(model.parameters(), lr=LR)
loss_fn = nn.CrossEntropyLoss()

start_epoch = 0

# =========================
# CHECKPOINT SAFE LOAD
# =========================
if os.path.exists(CHECKPOINT):
    print("🔄 carregando checkpoint...")

    ckpt = torch.load(CHECKPOINT, map_location=device)

    if "model" in ckpt and "optimizer" in ckpt:
        model.load_state_dict(ckpt["model"])
        optimizer.load_state_dict(ckpt["optimizer"])
        start_epoch = ckpt.get("epoch", 0) + 1

        print(f"✔ retomando do epoch {start_epoch}")

# =========================
# ENCODE
# =========================
def encode(text):
    return [vocab.get(w, 1) for w in text.split()]

# =========================
# BATCH BUILDER
# =========================
def get_batch():
    batch_x = []
    batch_y = []

    for _ in range(BATCH_SIZE):
        text = random.choice(texts)
        tokens = encode(text)

        if len(tokens) < SEQ_LEN + 1:
            continue

        i = random.randint(0, len(tokens) - SEQ_LEN - 1)

        x = tokens[i:i+SEQ_LEN]
        y = tokens[i+SEQ_LEN]

        batch_x.append(x)
        batch_y.append(y)

    return (
        torch.tensor(batch_x, dtype=torch.long).to(device),
        torch.tensor(batch_y, dtype=torch.long).to(device)
    )

# =========================
# TRAIN LOOP
# =========================
print("🔥 treino iniciado (modo 1 dia)")

for epoch in range(start_epoch, EPOCHS):

    total_loss = 0

    for step in range(STEPS_PER_EPOCH):

        x, y = get_batch()

        out = model(x)
        loss = loss_fn(out, y)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        total_loss += loss.item()

        if step % PRINT_EVERY == 0:
            print(f"epoch {epoch} step {step} loss {loss.item():.4f}")

    avg_loss = total_loss / STEPS_PER_EPOCH

    print("\n==============================")
    print(f"📊 EPOCH {epoch} FINAL")
    print(f"📉 AVG LOSS: {avg_loss:.4f}")
    print("==============================\n")

    # =========================
    # CHECKPOINT SEGURO
    # =========================
    torch.save({
        "model": model.state_dict(),
        "optimizer": optimizer.state_dict(),
        "epoch": epoch,
        "vocab_size": vocab_size,
        "avg_loss": avg_loss
    }, CHECKPOINT)

    print("💾 checkpoint salvo com segurança")

torch.save(model.state_dict(), "model_final.pth")
print("✔ treino concluído")
