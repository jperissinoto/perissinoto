acerto=0
erro=0
numero = int(input("Digite um número para treinar a tabuada: "))
for i in range (1, 11):
        print(f"{numero} x {i} = ? ")
        resposta = int (input("resposta: "))
        if resposta ==  numero * i:
            print("certo")
            acerto += 1
        else:
            erro+=1
            print("Incorreto")
            print(f"A resposta correta é {i*numero}")
print(f"A quantidade de acertos foi: {acerto} e erros: {erro}")

            
