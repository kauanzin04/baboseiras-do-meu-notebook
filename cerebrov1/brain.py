import torch
import torch.nn as nn
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

# =====================
# EMBEDDINGS (significado)
# =====================
embedder = SentenceTransformer("all-MiniLM-L6-v2")

# =====================
# FAISS MEMORY
# =====================
dim = 384
index = faiss.IndexFlatL2(dim)
memoria_textos = []


def add_to_memory(text):
    vec = embedder.encode(text)
    vec = np.array(vec, dtype="float32").reshape(1, -1)

    index.add(vec)
    memoria_textos.append(text)


def search_memory(query, k=3):
    vec = embedder.encode(query)
    vec = np.array(vec, dtype="float32").reshape(1, -1)

    _, I = index.search(vec, k)

    return [
        memoria_textos[i]
        for i in I[0]
        if i < len(memoria_textos)
    ]


# =====================
# CÉREBRO NEURAL
# =====================
class Cerebro(nn.Module):
    def __init__(self, vocab_size):
        super().__init__()
        self.emb = nn.Embedding(vocab_size, 128)
        self.fc1 = nn.Linear(128, 256)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(256, vocab_size)

    def forward(self, x):
        x = self.emb(x)
        x = x.mean(dim=1)
        x = self.relu(self.fc1(x))
        return self.fc2(x)