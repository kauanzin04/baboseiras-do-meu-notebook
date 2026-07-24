def calcular_media (soma, quantidade):
    return soma / quantidade

medias = [] #lista da media

while True:
    nome_aluno = (input("Digite seu nome: "))
    soma_notas = 0
    quantidade_notas = 0


    while True:
        nota = int(input("Digite sua nota: "))

        if nota == -1:
            print("Encerrando o programa...")
            break

        if nota < 0  or nota > 10:
            print ("Nota inválida")
            continue

        soma_notas = soma_notas + nota
        quantidade_notas = quantidade_notas + 1

    if quantidade_notas > 0:
        média = round(calcular_media(soma_notas, quantidade_notas), 2)
        medias.append(média) #armazena dados para usar depois
        print("\n----- Resultado do aluno -----")
        print (f"O nome do aluno é {nome_aluno}")
        print (f"teve {quantidade_notas} notas")
        print (f"A média foi {média}")
        if média >= 7:
            print("Aprovado")
        elif média >= 5:
            print("Recuperação")
        else:
            print("Reprovado")
    else:
        print("Não tem notas suficientes")

    continuar = input("Quer cadastrar outro aluno? (s/n): ")
    if continuar.lower() != "s":
        break

if len(medias) > 0:
    media_turma = sum(medias) / len(medias)
    print("Quantidade de alunos: ", len(medias))
    print("Média geral da turma: ", round(media_turma, 2))
    print("Maior média: ", max(medias))
    print("Menor média:", min(medias))
