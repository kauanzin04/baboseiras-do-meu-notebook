from voice import ouvir, falar
from control import executar
from brain import pensar
from config import WAKE_WORD

falar("Merlin online.")

while True:
    texto = ouvir()

    if not texto:
        continue

    if "sair" in texto:
        falar("Até mais.")
        break

    # COMANDOS DO PC
    resultado = executar(texto)
    if resultado:
        falar(resultado)
        continue

    # IA SÓ SE CHAMAR
    if texto.startswith(WAKE_WORD):
        pergunta = texto.replace(WAKE_WORD, "").strip()
        if pergunta:
            resposta = pensar(pergunta)
            falar(resposta)
        else:
            falar("Pode falar.")
        continue

    # FALLBACK
    falar("Não entendi o comando.")
