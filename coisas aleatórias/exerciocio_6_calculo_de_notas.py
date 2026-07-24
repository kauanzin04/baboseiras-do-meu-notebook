soma = 0
notas_válidas = 0

while True:
    nota = int(input("digite sua nota: "))

    if nota == -1:
        print("encerrando o programa...")
        break

    if nota < 0 or nota > 10:
        print("nota inválida")
        continue
    notas_válidas = notas_válidas + 1
    soma = soma + nota

if notas_válidas > 0:
    calcular_media = round(soma / notas_válidas, 2)
    print (f"A soma da suas notas é {soma}")
    print (f"A quantidade de notas foi {notas_válidas}")
    print (f"A média foi {calcular_media}")
else:
    print ("não dá pra dividir por zero")
