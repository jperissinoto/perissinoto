lista1=[]
lista2=[]
lista3=[]
while True:
    num= int(input("Digite um numero inteiro( 0 para sair)"))
    if num==0:
        break
    lista1.append(num)

for num in lista1:
    if num % 2 == 0: 
        lista3.append(num)
    else:
        lista2.append(num)