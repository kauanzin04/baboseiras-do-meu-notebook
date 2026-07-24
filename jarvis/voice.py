import speech_recognition as sr
import pyttsx3

r = sr.Recognizer()
r.pause_threshold = 2
r.energy_threshold = 300
r.dynamic_energy_threshold = True

engine = pyttsx3.init()

def falar(texto):
    print(f"🤖 Merlin: {texto}")
    engine.say(texto)
    engine.runAndWait()

def ouvir():
    with sr.Microphone() as source:
        print("🎤 Escutando...")
        try:
            audio = r.listen(source, timeout=2, phrase_time_limit=3)
        except sr.WaitTimeoutError:
            return ""

    try:
        texto = r.recognize_google(audio, language="pt-BR")
        print("🗣️ Você disse:", texto)
        return texto.lower()
    except sr.UnknownValueError:
        return ""
    except Exception as e:
        print("Erro voz:", e)
        return ""
