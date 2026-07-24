import time
import sys
import os

# função pra limpar o terminal (fica mais bonito)
def limpar():
    os.system('cls' if os.name == 'nt' else 'clear')

# efeito de digitação
def digitar(texto, velocidade=0.05):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        time.sleep(velocidade)
    print()

# ===== COLOCA SUA LETRA AQUI =====
frases = [
    ("Te vivo...", 2),
    ("Cada segundo sem você...", 3),
    ("Sem saber como explicar...", 3),
    ("É impossível não sentir...", 4),
]

# ===== EXECUÇÃO =====
limpar()

print("\n🎵 Tocando música...\n")
time.sleep(2)

for frase, pausa in frases:
    limpar()
    print("\n")
    digitar(frase, 0.07)
    time.sleep(pausa)

limpar()