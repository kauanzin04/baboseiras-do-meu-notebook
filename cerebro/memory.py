import json
import os

MEM_FILE = "data_store/memory.json"


def load_memory():
    if not os.path.exists(MEM_FILE):
        return []

    with open(MEM_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_memory(data):
    os.makedirs("data_store", exist_ok=True)

    with open(MEM_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def add_memory(text):
    data = load_memory()
    data.append(text)
    save_memory(data)
