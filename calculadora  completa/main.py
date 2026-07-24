import operacoes

# ===================== MENUS =====================

def menu_principal():
    return int(input(
        "\n============= CALCULADORA =============\n"
        "1. Matemática Básica\n"
        "2. Matemática Científica\n"
        "3. Álgebra\n"
        "4. Geometria\n"
        "5. Financeira e Estatística\n"
        "6. Sair\n"
        "Escolha uma categoria: "
    ))


def menu_basico():
    return int(input(
        "\n========= MATEMÁTICA BÁSICA =========\n"
        "1. Soma\n"
        "2. Subtração\n"
        "3. Multiplicação\n"
        "4. Divisão\n"
        "5. Divisão Inteira\n"
        "6. Resto da Divisão\n"
        "7. Potência\n"
        "0. Voltar\n"
        "Escolha: "
    ))


def menu_cientifico():
    return int(input(
        "\n======= MATEMÁTICA CIENTÍFICA =======\n"
        "1. Raiz Quadrada\n"
        "2. Raiz Cúbica\n"
        "3. Raiz Enésima\n"
        "4. Valor Absoluto\n"
        "5. Arredondamento\n"
        "6. Piso (Floor)\n"
        "7. Teto (Ceil)\n"
        "8. Fatorial\n"
        "9. Logaritmo\n"
        "10. Logaritmo Natural\n"
        "11. Exponencial\n"
        "12. Seno\n"
        "13. Cosseno\n"
        "14. Tangente\n"
        "15. Arco Seno\n"
        "16. Arco Cosseno\n"
        "17. Arco Tangente\n"
        "18. Graus → Radianos\n"
        "19. Radianos → Graus\n"
        "0. Voltar\n"
        "Escolha: "
    ))


def menu_algebra():
    return int(input(
        "\n============= ÁLGEBRA =============\n"
        "1. MDC\n"
        "2. MMC\n"
        "3. Número Primo\n"
        "4. Fibonacci\n"
        "5. Permutação\n"
        "6. Arranjo\n"
        "7. Combinação\n"
        "8. Equação do 1º Grau\n"
        "9. Delta\n"
        "10. Equação do 2º Grau (Bhaskara)\n"
        "0. Voltar\n"
        "Escolha: "
    ))


def menu_geometria():
    return int(input(
        "\n============ GEOMETRIA ============\n"
        "1. Hipotenusa\n"
        "2. Distância entre Dois Pontos\n"
        "3. Área de Figuras\n"
        "4. Perímetro de Figuras\n"
        "5. Volume de Sólidos\n"
        "0. Voltar\n"
        "Escolha: "
    ))


def menu_financeiro():
    return int(input(
        "\n===== FINANCEIRA E ESTATÍSTICA =====\n"
        "1. Média Aritmética\n"
        "2. Média Ponderada\n"
        "3. Porcentagem\n"
        "4. Regra de Três\n"
        "5. Juros Simples\n"
        "6. Juros Compostos\n"
        "7. Valor Máximo\n"
        "8. Valor Mínimo\n"
        "0. Voltar\n"
        "Escolha: "
    ))

while True:

    categoria = menu_principal()

    if categoria == 6:
        print("Até mais!")
        break

    elif categoria == 1:
        opcao = menu_basico()

    elif categoria == 2:
        opcao = menu_cientifico()

    elif categoria == 3:
        opcao = menu_algebra()

    elif categoria == 4:
        opcao = menu_geometria()

    elif categoria == 5:
        opcao = menu_financeiro()

    else:
        print("Categoria inválida!")
        continue

    # ===== ENTRADA DOS DADOS =====
    try:
        if categoria == 1:  # Matemática Básica

            if opcao in [1, 2, 3, 4, 5, 6, 7]:
                numero1 = float(input("Digite o primeiro número: "))
                numero2 = float(input("Digite o segundo número: "))

        elif categoria == 2:  # Científica

            if opcao in [1,2,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19]:
                numero1 = float(input("Digite um número: "))

            elif opcao == 3:
                numero1 = float(input("Digite o número: "))
                numero2 = float(input("Digite o índice da raiz: "))

            elif opcao == 9:
                numero1 = float(input("Digite o número: "))
                numero2 = float(input("Digite a base do logaritmo: "))

        elif categoria == 3:  # Álgebra

            if opcao in [1,2,5,6,7]:
                numero1 = float(input("Primeiro número: "))
                numero2 = float(input("Segundo número: "))

            elif opcao == 3:
                numero1 = int(input("Digite um número inteiro: "))

            elif opcao == 4:
                numero1 = int(input("Quantos termos da sequência? "))

            elif opcao == 8:
                numero1 = float(input("Coeficiente a: "))
                numero2 = float(input("Coeficiente b: "))

            elif opcao in [9,10]:
                a = float(input("Valor de A: "))
                b = float(input("Valor de B: "))
                c = float(input("Valor de C: "))

        elif categoria == 4:  # Geometria

            print("Entradas da geometria serão adicionadas aqui.")

        elif categoria == 5:  # Financeira

            print("Entradas da financeira serão adicionadas aqui.")
    except ValueError:
        print("digite um numero e não deixe espaços em branco")
        continue
    # ===== CÁLCULOS =====

    if categoria == 1:

        if opcao == 1:
            print(f"\nResultado: {operacoes.soma(numero1, numero2)}")

        elif opcao == 2:
            print(f"\nResultado: {operacoes.subtracao(numero1, numero2)}")

        elif opcao == 3:
            print(f"\nResultado: {operacoes.multiplicacao(numero1, numero2)}")

        elif opcao == 4:
            print(f"\nResultado: {operacoes.divisao(numero1, numero2)}")

        elif opcao == 5:
            print(f"\nResultado: {operacoes.divisao_inteira(numero1, numero2)}")

        elif opcao == 6:
            print(f"\nResultado: {operacoes.resto_divisao(numero1, numero2)}")

        elif opcao == 7:
            print(f"\nResultado: {operacoes.potencia(numero1, numero2)}")

    elif categoria == 2:

        if opcao == 1:
            print(f"\nResultado: {operacoes.raiz_quadrada(numero1)}")

        elif opcao == 2:
            print(f"\nResultado: {operacoes.raiz_cubica(numero1)}")