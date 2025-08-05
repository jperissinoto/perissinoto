soma = 0
maior = 0
menor = 999999
for i in range(7):
    num = int(input("Digite um valor: "))
    if num > maior :
        maior = num
    if num < menor:
         menor = num
    soma += num
print("O maior valor foi {}.formt(maior)")
print("O menor numero foi {}.format(menor)")
print("A media dos valores foi {}.format(soma/7)")
        