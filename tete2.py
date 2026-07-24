import argparse
import json
import os

import torch

from brain import Cerebro


def parse_args():
    parser = argparse.ArgumentParser(description="Conversa simples com o Cerebro treinado.")
    parser.add_argument("--vocab", default="vocab_clean.json")
    parser.add_argument("--checkpoint", default="checkpoint_clean_best.pth")
    parser.add_argument("--max-new-tokens", type=int, default=80)
    parser.add_argument("--temperature", type=float, default=0.4)
    parser.add_argument("--top-k", type=int, default=10)
    parser.add_argument("--repetition-penalty", type=float, default=1.15)
    parser.add_argument("--no-repeat-ngram-size", type=int, default=3)
    parser.add_argument("--seed", type=int, default=None)
    return parser.parse_args()

#temperature:
#0.5 = mais repetitivo, mas menos doido
#0.7 = bom para testar qualidade
#0.9 = mais criativo, mas pode falar mais besteira
#1.2 = bem caótico

def encode(text, vocab):
    return [vocab.get(word, 1) for word in text.lower().split()]


def decode(ids, inv_vocab):
    words = [inv_vocab.get(int(i), "<unk>") for i in ids]
    return " ".join(w for w in words if w not in {"<pad>", "<unk>"})


@torch.no_grad()
def banned_ngram_tokens(token_ids, ngram_size):
    if ngram_size <= 0 or len(token_ids) + 1 < ngram_size:
        return set()

    prefix = tuple(token_ids[-(ngram_size - 1) :])
    banned = set()
    for i in range(len(token_ids) - ngram_size + 1):
        ngram = token_ids[i : i + ngram_size]
        if tuple(ngram[:-1]) == prefix:
            banned.add(ngram[-1])
    return banned


@torch.no_grad()
def generate_stable(
    model,
    idx,
    max_new_tokens,
    temperature,
    top_k,
    repetition_penalty,
    no_repeat_ngram_size,
):
    model.eval()

    for _ in range(max_new_tokens):
        idx_cond = idx[:, -model.block_size :]
        logits, _ = model(idx_cond)
        logits = logits[:, -1, :]

        if repetition_penalty and repetition_penalty > 1.0:
            for token_id in set(idx[0].tolist()):
                logits[:, token_id] /= repetition_penalty

        for token_id in banned_ngram_tokens(idx[0].tolist(), no_repeat_ngram_size):
            logits[:, token_id] = -float("inf")

        logits = logits / max(temperature, 1e-6)

        if top_k is not None and top_k > 0:
            values, _ = torch.topk(logits, min(top_k, logits.size(-1)))
            logits[logits < values[:, [-1]]] = -float("inf")

        probs = torch.softmax(logits, dim=-1)
        next_id = torch.multinomial(probs, num_samples=1)
        idx = torch.cat((idx, next_id), dim=1)

    return idx


def main():
    args = parse_args()
    if args.seed is not None:
        torch.manual_seed(args.seed)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    if not os.path.exists(args.checkpoint):
        print(f"Checkpoint nao encontrado: {args.checkpoint}")
        print("Treine primeiro com: python train.py")
        return

    with open(args.vocab, "r", encoding="utf-8") as f:
        vocab = json.load(f)

    inv_vocab = {i: w for w, i in vocab.items()}
    ckpt = torch.load(args.checkpoint, map_location=device)
    config = ckpt.get("config", {})

    model = Cerebro(
        vocab_size=len(vocab),
        block_size=config.get("block_size", 64),
        n_embd=config.get("n_embd", 256),
        n_layer=config.get("n_layer", 4),
        n_head=config.get("n_head", 4),
        dropout=config.get("dropout", 0.1),
    ).to(device)
    model.load_state_dict(ckpt["model"])
    model.eval()

    print("IA carregada. Digite algo ou use Ctrl+C para sair.")

    while True:
        try:
            prompt = input("\nVoce: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nSaindo.")
            break

        if not prompt:
            continue

        tokens = encode(prompt, vocab)
        if not tokens:
            tokens = [1]

        x = torch.tensor([tokens], dtype=torch.long, device=device)
        out = generate_stable(
            model,
            x,
            args.max_new_tokens,
            args.temperature,
            args.top_k,
            args.repetition_penalty,
            args.no_repeat_ngram_size,
        )

        new_tokens = out[0, len(tokens) :].tolist()
        print("\nIA:", decode(new_tokens, inv_vocab))


if __name__ == "__main__":
    main()
