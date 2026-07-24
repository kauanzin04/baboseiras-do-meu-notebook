from datasets import load_dataset

dataset = load_dataset(
    "wikimedia/wikipedia",
    "20231101.pt",
    split="train"
)

print(dataset[0]["text"][:500])