from datasets import load_dataset
import json

print("📥 criando vocabulário fixo...")

dataset = load_dataset("wikimedia/wikipedia", "20231101.pt", split="train")

texts = [dataset[i]["text"].lower() for i in range(5000)]

words = set()

for t in texts:
    words.update(t.split())

vocab = {w: i+2 for i, w in enumerate(sorted(words))}

vocab["<pad>"] = 0
vocab["<unk>"] = 1

with open("vocab.json", "w", encoding="utf-8") as f:
    json.dump(vocab, f)

print("✔ vocab salvo fixo!")
