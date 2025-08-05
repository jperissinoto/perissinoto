while True:
    nome = input("Digite seu nome: ")
    senha = input("Digite sua senha: ")
    if nome == senha:
        print("A sua senha está igual ao nome, digite novamente")
    else:
        print("Sua senha foi aceita")
        break

