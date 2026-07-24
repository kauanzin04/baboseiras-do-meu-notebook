import pyttsx3

engine = pyttsx3.init()
engine.say("olá Selma")
engine.runAndWait()

engine.setProperty('rate', 170)      # velocidade
engine.setProperty('volume', 1.0)    # volume (0.0 a 1.0)

voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # muda a voz
