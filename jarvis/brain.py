import requests
from config import OLLAMA_URL, OLLAMA_MODEL

def pensar(pergunta):
    try:
        resposta = requests.post(
            OLLAMA_URL,
            json={
                "model": OLLAMA_MODEL,
                "prompt": pergunta,
                "stream": False
            },
            timeout=10
        )

        if resposta.status_code == 200:
            return resposta.json().get("response", "").strip()

    except Exception as e:
        print("Erro IA:", e)

    return "Não consegui pensar nisso agora."
