from datetime import datetime, date, time, timedelta
agora = datetime.now()

data = agora.date()
#print(data)
#hora = agora.time()
pergunta = input ("que dia é hoje ? (AAAA-MM-DD) ")

try:
    resposta = datetime.strptime(pergunta, "%Y-%m-%d").date()
except ValueError:
    print("valor errado coloque no formato (AAAA-MM-DD)")
    exit()

if resposta != data:
    print("o dia está errado")
else:
    print("o dia está certo")

#print("dia:", data)
#prit("hora:", hora)

#print(f"hoje é dia {data} e a hora é {hora}")