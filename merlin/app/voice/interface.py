from __future__ import annotations

import re
import threading
import unicodedata
from dataclasses import dataclass

import pyttsx3
import speech_recognition as sr


@dataclass(slots=True)
class HeardCommand:
    raw_text: str
    command_text: str | None


class VoiceAssistant:
    def __init__(self, wake_word: str = "merlin") -> None:
        self.wake_word = wake_word
        self.recognizer = sr.Recognizer()
        self.recognizer.pause_threshold = 0.8
        self.recognizer.energy_threshold = 250
        self.recognizer.dynamic_energy_threshold = True
        self.engine = pyttsx3.init()
        self._lock = threading.RLock()

    def speak(self, text: str) -> None:
        print(f"Merlin: {text}")
        with self._lock:
            self.engine.say(text)
            self.engine.runAndWait()

    def listen_once(self) -> HeardCommand | None:
        try:
            with sr.Microphone() as source:
                print("Ouvindo...")
                self.recognizer.adjust_for_ambient_noise(source, duration=0.6)
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=8)

            raw_text = self.recognizer.recognize_google(audio, language="pt-BR")
            print(f"Voce: {raw_text}")
            return HeardCommand(raw_text=raw_text, command_text=self._extract_command(raw_text))
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            print("Merlin: nao entendi o que voce falou.")
            return None
        except Exception as exc:
            print(f"Merlin: erro ao ouvir: {exc}")
            return None

    def _extract_command(self, raw_text: str) -> str | None:
        lowered = self._normalize(raw_text)
        wake_variants = {self._normalize(self.wake_word), "merlin", "merlim", "merlyn"}
        for wake in wake_variants:
            match = re.match(rf"^({wake})\b[\s,.:;!-]*(.*)$", lowered)
            if match:
                spoken_tail = raw_text[len(match.group(1)):].lstrip(" ,.:;!-")
                return spoken_tail or None
        return None

    def _normalize(self, text: str) -> str:
        normalized = unicodedata.normalize("NFKD", text)
        return "".join(ch for ch in normalized if not unicodedata.combining(ch)).lower().strip()
