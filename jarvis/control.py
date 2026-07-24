import pyautogui
import os
import time
import pygetwindow as gw

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.1

# ---------------- UTILIDADES OPERA ----------------
def obter_janela_opera():
    for w in gw.getAllWindows():
        if w.title and "opera" in w.title.lower():
            return w
    return None

def abrir_opera():
    janela = obter_janela_opera()
    if janela:
        try:
            if janela.isMinimized:
                janela.restore()
                time.sleep(0.3)
            janela.activate()
        except:
            pass
        return True
    
    os.system("start opera")
    time.sleep(1)
    return True

# ---------------- COMANDOS ----------------
def executar(comando):
    comando = comando.lower()

    # -------- OPERA --------
    if "abrir navegador" in comando or "abrir opera" in comando:
        abrir_opera()
        return "Navegador aberto."

    if "minimizar navegador" in comando:
        j = obter_janela_opera()
        if j:
            j.minimize()
            return "Navegador minimizado."
        return "Navegador não encontrado."

    if "fechar navegador" in comando:
        j = obter_janela_opera()
        if j:
            j.activate()
            pyautogui.hotkey("alt", "f4")
            return "Navegador fechado."
        return "Navegador não encontrado."

    # -------- ABAS --------
    if "nova aba" in comando:
        pyautogui.hotkey("ctrl", "t")
        return "Nova aba."

    # -------- SITES (FORMA CERTA) --------
    if "abrir youtube" in comando:
        os.system('start "" "https://www.youtube.com"')
        return "Abrindo YouTube."

    if "abrir whatsapp" in comando:
        os.system('start "" "https://web.whatsapp.com"')
        return "Abrindo WhatsApp."

    if "abrir chat" in comando:
        os.system('start "" "https://www.chatgpt.com"')
        return "Abrindo ChatGPT."

    if "abrir arquivos" in comando:
        # Coloque o caminho completo do executável
        caminho = r"C:\Windows\explorer.exe"
        os.startfile(caminho)
        return "abrindo arquivos"

    return None
