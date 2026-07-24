import torch
import json

from cerebrov1.brain import Cerebro

DEVICE = torch.device("cpu")

# =====================
# VOCAB
# =====================
with open("vocab.json", "r", encoding="utf-8") as f:
    vocab = json.load(f)

inv_vocab = {v: k for k, v in vocab.items()}

vocab_size = len(vocab)

# =====================
# MODELO
# =====================
model = Cerebro(vocab_size)

checkpoint = torch.load(
    "checkpoint.pth",
    map_location=DEVICE
)

model.load_state_dict(checkpoint["model"])
model.eval()

SEQ_LEN = 30

# =====================
# ENCODE
# =====================
def encode(text):
    return [
        vocab.get(word.lower(), 1)
        for word in text.split()
    ]

# =====================
# CHAT
# =====================
print("🧠 IA carregada")
print("Digite algo. Ctrl+C para sair.")

while True:

    texto = input("\nVocê: ")

    tokens = encode(texto)

    while len(tokens) < SEQ_LEN:
        tokens.insert(0, 0)

    tokens = tokens[-SEQ_LEN:]

    x = torch.tensor(
        [tokens],
        dtype=torch.long
    )

    with torch.no_grad():
        out = model(x)

    probs = torch.softmax(out, dim=1)

    topk = torch.topk(probs, k=10)

    melhor_id = topk.indices[0][0].item()

    print(
        f"\n🤖 Resposta principal: "
        f"{inv_vocab.get(melhor_id, '?')}"
    )

    print("\n📊 TOP 10 previsões:")

    for idx, prob in zip(
        topk.indices[0],
        topk.values[0]
    ):
        palavra = inv_vocab.get(
            idx.item(),
            "?"
        )

        print(
            f"{palavra:20s} "
            f"{prob.item()*100:.2f}%"
        )