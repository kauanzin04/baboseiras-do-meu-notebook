from validate_docbr import CPF, CNPJ

cpf = CPF()
cnpj = CNPJ()

pergunta = input ("digite seu cpf ou cnpj: ")
try:
    if pergunta == cpf.validate:
        print ("acesso permitido")
    else:
        print ("acesso negado")
except:
    print ("digite algo valido ")