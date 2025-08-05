nome=str(input("Digite seu nome"))
idade=int(input("Digites sua idade"))
tem_carteira = str(input("Voce possui CHN"))
veiculo= str(input("Voce possui algum veiculo(Carro,Moto...)?:"))
if idade>=18:
    if tem_carteira == "sim":
        if veiculo == "sim":
          print("Pode dirigir")
        else:
            print("Voce precisa de veiculo")
    else:
        print("Precisa tirar sua CHN")
else:
    print("Voce precisa ser maoir de idade")      