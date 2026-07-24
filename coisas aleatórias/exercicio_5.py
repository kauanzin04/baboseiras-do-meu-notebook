soma = 0
contador = 0

while True:
    
    numero = int(input("digite um numero: "))

    if numero == 0:
        print ("encerrando...")
        break

    soma = soma + numero
    contador = contador + 1

if contador > 0:
    calcular_media = round(soma /  contador,2)
    print (f"A soma dos números é {soma}")
    print (f"Você digitou {contador} números")
    print (f"e a média foi {calcular_media}")

else:
    print ("Nenhum número foi digitado")

