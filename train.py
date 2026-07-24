import argparse
import json
import os
import random
import re
import time
import unicodedata

import torch
from datasets import load_dataset

from brain import Cerebro


SAMPLE_PROMPTS = [
    "o brasil e um pais",
    "a cidade de sao paulo",
    "a inteligencia artificial e",
]


BOILERPLATE_PHRASES = (
    "asteroide da cintura principal",
    "foi descoberto no dia",
    "possui uma excentricidade",
    "uma inclinação de",
    "reforma administrativa nacional",
    "pela agregação das antigas freguesias",
    "localidades de portugal",
)


def parse_args():
    parser = argparse.ArgumentParser(description="Treina o Cerebro com Wikipedia limpa.")
    parser.add_argument("--vocab", default="vocab_clean.json")
    parser.add_argument("--checkpoint", default="checkpoint_clean.pth")
    parser.add_argument("--best-checkpoint", default=None)
    parser.add_argument("--dataset", default="wikimedia/wikipedia")
    parser.add_argument("--dataset-config", default="20231101.pt")
    parser.add_argument("--seq-len", type=int, default=32)
    parser.add_argument("--batch-size", type=int, default=2)
    parser.add_argument("--max-steps", type=int, default=10000000)
    parser.add_argument("--time-limit-hours", type=float, default=None)
    parser.add_argument("--save-every", type=int, default=200)
    parser.add_argument("--log-every", type=int, default=10)
    parser.add_argument("--sample-every", type=int, default=500)
    parser.add_argument("--lr", type=float, default=3e-4)
    parser.add_argument("--n-embd", type=int, default=128)
    parser.add_argument("--n-layer", type=int, default=2)
    parser.add_argument("--n-head", type=int, default=4)
    parser.add_argument("--dropout", type=float, default=0.1)
    parser.add_argument("--max-unk-ratio", type=float, default=0.20)
    parser.add_argument("--seed", type=int, default=1337)
    return parser.parse_args()


def strip_accents(text):
    text = unicodedata.normalize("NFKD", text)
    return "".join(ch for ch in text if not unicodedata.combining(ch))


def load_vocab(path):
    with open(path, "r", encoding="utf-8") as f:
        vocab = json.load(f)
    inv_vocab = {i: w for w, i in vocab.items()}
    return vocab, inv_vocab


def clean_text(text):
    text = text.lower()
    lines = []

    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue

        plain = strip_accents(line)
        plain = f" {plain} "
        if line.startswith(("categoria:", "category:")):
            continue
        if " municipios " in plain and " localidades " in plain:
            continue
        if " categorias " in plain or " paginas " in plain:
            continue
        if line.count(" ") < 3:
            continue
        if any(phrase in plain for phrase in BOILERPLATE_PHRASES):
            continue
        lines.append(line)

    text = " ".join(lines)
    text = re.sub(r"\([^)]*\)", " ", text)
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"[^\w.,;:!? -]+", " ", text, flags=re.UNICODE)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def encode(text, vocab):
    return [vocab.get(word, 1) for word in clean_text(text).split()]


def decode(ids, inv_vocab):
    words = [inv_vocab.get(int(i), "<unk>") for i in ids]
    return " ".join(w for w in words if w not in {"<pad>", "<unk>"})


def make_stream(args):
    return iter(
        load_dataset(
            args.dataset,
            args.dataset_config,
            split="train",
            streaming=True,
        )
    )


def next_training_example(stream, vocab, seq_len, max_unk_ratio):
    while True:
        row = next(stream)
        cleaned = clean_text(row.get("text", ""))
        plain = strip_accents(cleaned)
        if any(phrase in plain for phrase in BOILERPLATE_PHRASES):
            continue

        tokens = [vocab.get(word, 1) for word in cleaned.split()]
        if len(tokens) < seq_len + 1:
            continue

        unk_ratio = tokens.count(1) / max(len(tokens), 1)
        if unk_ratio > max_unk_ratio:
            continue

        start = random.randint(0, len(tokens) - seq_len - 1)
        chunk = tokens[start : start + seq_len + 1]
        return chunk[:-1], chunk[1:]


def get_batch(stream, vocab, seq_len, batch_size, device, max_unk_ratio):
    xs, ys = [], []
    while len(xs) < batch_size:
        x, y = next_training_example(stream, vocab, seq_len, max_unk_ratio)
        xs.append(x)
        ys.append(y)

    return (
        torch.tensor(xs, dtype=torch.long, device=device),
        torch.tensor(ys, dtype=torch.long, device=device),
    )


def save_checkpoint(path, model, optimizer, step, args, loss, avg_loss, best_loss):
    torch.save(
        {
            "model": model.state_dict(),
            "optimizer": optimizer.state_dict(),
            "step": step,
            "loss": float(loss),
            "avg_loss": float(avg_loss),
            "best_loss": float(best_loss),
            "config": {
                "block_size": args.seq_len,
                "n_embd": args.n_embd,
                "n_layer": args.n_layer,
                "n_head": args.n_head,
                "dropout": args.dropout,
            },
        },
        path,
    )


@torch.no_grad()
def print_samples(model, vocab, inv_vocab, device):
    model.eval()
    print("\nAmostras:")
    for prompt in SAMPLE_PROMPTS:
        tokens = encode(prompt, vocab)
        if not tokens:
            tokens = [1]
        x = torch.tensor([tokens], dtype=torch.long, device=device)
        out = model.generate(x, max_new_tokens=35, temperature=0.35, top_k=8)
        new_tokens = out[0, len(tokens) :].tolist()
        print(f"- {prompt} -> {decode(new_tokens, inv_vocab)}")
    print()
    model.train()


def main():
    args = parse_args()
    if args.best_checkpoint is None:
        root, ext = os.path.splitext(args.checkpoint)
        args.best_checkpoint = f"{root}_best{ext or '.pth'}"

    random.seed(args.seed)
    torch.manual_seed(args.seed)
    torch.set_num_threads(max(torch.get_num_threads(), 1))

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    use_amp = device.type == "cuda"
    print(f"Dispositivo: {device}")

    if not os.path.exists(args.vocab):
        raise FileNotFoundError(f"Vocabulario nao encontrado: {args.vocab}")

    print("Carregando vocabulario...")
    vocab, inv_vocab = load_vocab(args.vocab)
    print(f"Vocabulario: {len(vocab):,} tokens")

    print("Criando modelo...")
    model = Cerebro(
        vocab_size=len(vocab),
        block_size=args.seq_len,
        n_embd=args.n_embd,
        n_layer=args.n_layer,
        n_head=args.n_head,
        dropout=args.dropout,
    ).to(device)

    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=0.01)
    scaler = torch.amp.GradScaler("cuda", enabled=use_amp)
    start_step = 0
    best_loss = float("inf")

    if os.path.exists(args.checkpoint):
        print(f"Retomando checkpoint: {args.checkpoint}")
        ckpt = torch.load(args.checkpoint, map_location=device)
        model.load_state_dict(ckpt["model"])
        optimizer.load_state_dict(ckpt["optimizer"])
        start_step = int(ckpt.get("step", 0)) + 1
        best_loss = float(ckpt.get("best_loss", ckpt.get("avg_loss", ckpt.get("loss", best_loss))))

    print("Abrindo Wikipedia em modo streaming...")
    stream = make_stream(args)

    model.train()
    t0 = time.time()
    deadline = None if args.time_limit_hours is None else t0 + args.time_limit_hours * 3600
    last_loss = None
    avg_loss = None

    for step in range(start_step, args.max_steps):
        if deadline is not None and time.time() >= deadline:
            print("Tempo limite atingido. Salvando antes de sair...")
            break

        while True:
            try:
                x, y = get_batch(
                    stream,
                    vocab,
                    args.seq_len,
                    args.batch_size,
                    device,
                    args.max_unk_ratio,
                )
                break
            except Exception as exc:
                print(f"Falha lendo dataset: {exc}. Reabrindo stream em 5s...")
                time.sleep(5)
                stream = make_stream(args)

        optimizer.zero_grad(set_to_none=True)
        with torch.amp.autocast("cuda", enabled=use_amp):
            _, loss = model(x, y)

        scaler.scale(loss).backward()
        scaler.unscale_(optimizer)
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        scaler.step(optimizer)
        scaler.update()

        last_loss = loss.item()
        avg_loss = last_loss if avg_loss is None else 0.98 * avg_loss + 0.02 * last_loss

        if step == start_step or step % args.log_every == 0:
            elapsed = max(time.time() - t0, 1e-6)
            steps_per_hour = (step - start_step + 1) / elapsed * 3600
            print(
                f"step {step:7d} | loss {last_loss:.4f} | "
                f"media {avg_loss:.4f} | {steps_per_hour:.0f} steps/h"
            )

        if step > start_step and step % args.save_every == 0:
            save_checkpoint(args.checkpoint, model, optimizer, step, args, last_loss, avg_loss, best_loss)
            print(f"Checkpoint salvo em {args.checkpoint}")

            if avg_loss < best_loss:
                best_loss = avg_loss
                save_checkpoint(
                    args.best_checkpoint,
                    model,
                    optimizer,
                    step,
                    args,
                    last_loss,
                    avg_loss,
                    best_loss,
                )
                print(f"Melhor checkpoint salvo em {args.best_checkpoint}")

        if step > start_step and args.sample_every > 0 and step % args.sample_every == 0:
            print_samples(model, vocab, inv_vocab, device)

    if last_loss is not None and avg_loss is not None:
        final_step = min(step, args.max_steps - 1)
        save_checkpoint(args.checkpoint, model, optimizer, final_step, args, last_loss, avg_loss, best_loss)
        print(f"Treino pausado/finalizado. Checkpoint salvo em {args.checkpoint}")


if __name__ == "__main__":
    main()
