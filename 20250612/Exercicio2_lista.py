lista=[]
qnt=0
while True:
    palavra= (input("Digite uma palavra ou 0 para sair:"))
    if palavra=="0":
        break
    lista.append(palavra)
palavra=str(input("Digite a palavra que dejesa contar: "))
if palavra in lista:
    qnt = lista.count(palavra)
    print(f"A palavra apareceu na lista: {qnt}vezes")

