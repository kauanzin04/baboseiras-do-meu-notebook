nome = input("Digite seu nome: ")
produtos = int(input("Quantos produtos vc comprou? "))

total = 0

for i in range (produtos):
    preço = float(input("Qual o preço do produto? "))
    total = total + preço

if total > 100:
    desconto = total / 10
    valor_final = total - desconto
    print(f"Seu desconto foi de {desconto}")
    print(f"O total deu {valor_final}")
    print(f"preço original era {total}")
    
else:
    print("Você não tem desconto")
    print("preço:", total)
