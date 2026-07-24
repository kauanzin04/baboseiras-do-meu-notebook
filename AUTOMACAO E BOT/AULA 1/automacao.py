# pyautogui.click = clicar
# pyautogui.write = escrever
# pyautogui.press = pressionar
# pyautogui.hotkey = atalho
# pyautogui.PAUSE = tempo de espera entre cada ação
# pyautogui.position() = para descobrir as coordenadas do mouse
#pyautogui.scroll = para rolar a página para cima ou para baixo, dependendo do valor positivo ou negativo

import pyautogui
import time

email = "teste@teste.com"

link_meu_site = 'https://baleiabrancacapital.baleiabrancacapital.workers.dev/login' 
link_youtube = 'https://www.youtube.com/'
teste_de_login = 'https://www.ethos.org.br/teste-login/'
pyautogui.PAUSE = 1

pyautogui.press('win')
pyautogui.write('opera')
pyautogui.press('enter')

pyautogui.click(x=776, y=68)
pyautogui.write(teste_de_login)
pyautogui.press('enter')

time.sleep(4)

pyautogui.click(x=801, y=623) # clicar no campo de email
pyautogui.write(email) # escrever o email
pyautogui.press('tab') # pressionar tab para ir para o campo de senha
pyautogui.write('123456') # escrever a senha
pyautogui.press('enter') # pressionar enter para enviar o formulário