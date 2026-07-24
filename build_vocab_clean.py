import argparse
import json
import re
from collections import Counter

from datasets import load_dataset


def parse_args():
    parser = argparse.ArgumentParser(description="Cria um vocabulario menor e limpo da Wikipedia.")
    parser.add_argument("--output", default="vocab_clean.json")
    parser.add_argument("--dataset", default="wikimedia/wikipedia")
    parser.add_argument("--dataset-config", default="20231101.pt")
    parser.add_argument("--max-texts", type=int, default=20000)
    parser.add_argument("--max-vocab-size", type=int, default=50000)
    parser.add_argument("--min-count", type=int, default=2)
    return parser.parse_args()


def clean_text(text):
    text = text.lower()
    lines = []

    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith(("categoria:", "category:")):
            continue
        if " municipios " in f" {line} " and " localidades " in f" {line} ":
            continue
        if " municípios " in f" {line} " and " localidades " in f" {line} ":
            continue
        if line.count(" ") < 3:
            continue
        lines.append(line)

    text = " ".join(lines)
    text = re.sub(r"\([^)]*\)", " ", text)
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"[^a-zà-ÿ0-9.,;:!? -]+", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def main():
    args = parse_args()
    print("Abrindo Wikipedia em streaming...")
    dataset = load_dataset(
        args.dataset,
        args.dataset_config,
        split="train",
        streaming=True,
    )

    counter = Counter()
    total = 0

    for row in dataset:
        text = clean_text(row.get("text", ""))
        counter.update(text.split())
        total += 1

        if total % 1000 == 0:
            print(f"textos lidos: {total:,} | palavras unicas: {len(counter):,}")

        if total >= args.max_texts:
            break

    words = [
        word
        for word, count in counter.most_common(args.max_vocab_size - 2)
        if count >= args.min_count
    ]
    vocab = {"<pad>": 0, "<unk>": 1}
    vocab.update({word: i + 2 for i, word in enumerate(words)})

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(vocab, f, ensure_ascii=False)

    print(f"Vocabulario salvo em {args.output}: {len(vocab):,} tokens")


if __name__ == "__main__":
    main()
