import pyttsx3  # pyright: ignore[reportMissingImports]

def falar(texto):
    fala = pyttsx3.init()
    fala.say(texto)
    fala.runAndWait()
    fala.stop()

while True:
    comando = input("comando...: ").strip().lower()

    if comando == "horas":
        texto = "eu não sei que horas são"

    elif comando == "dia":
        texto = "eu não sei que dia é"

    elif comando == "sair":
        falar("encerrando programa...")
        break

    else:
        texto = "comando não reconhecido"

    falar(texto)