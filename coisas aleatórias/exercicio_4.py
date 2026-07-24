while True:
    numero = int(input("digite um numero: "))

    if numero == 0:
        print("encerrando...")
        break

    if numero % 2 == 0: 
        tipo = "par"
    else:
        tipo = "impar"


    if numero > 0:
        sinal = "positivo"
    else:
        sinal = "negativo"

    print(f"numero {tipo} e {sinal}")