lista = []

while True:
    print("\n1 - adicionar tarefa: ")
    print("2 - listar tarefa")
    print("3 - sair")
    print("4 - puxar arquivo")

    opção = input("escolha: ")

    if opção == "1":
       tarefa = input ("qual é a tarefa que deseja adicionar: ").strip()
       if tarefa.isspace() or tarefa == "":
           print ("vazia ou com espaço")
       else:
        lista.append(tarefa)
        print("tarefa adicionada a lista...")

    elif opção == "2":
        if not lista:
            print("sua lista está vazia")
        else:
            for i, t in enumerate(lista, start=1):
                print(f"{i} - {t}")

    elif opção == "3":
        print("encerrando o programa...")
        break

    elif opção == "4":
        import os
        caminho = os.path.join(os.path.dirname(__file__), "tarefas.txt")
        print("PROCURANDO EM:", caminho)

        with open(caminho, "r", encoding="utf-8") as arquivo:
            print(arquivo.read())

    else:
        print("não foi encontrada essa opção")
