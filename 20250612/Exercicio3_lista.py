lista1=[]
lista2=[]
lista3=[]
while True:
    num= int(input("Digite um numero inteiro( 0 para sair)"))
    if num==0:
        break
    lista1.append(num)

for num in lista1:
    qnt = lista1.count(num)
    if qnt==1: 
        lista3.append(num)
    else:
        lista2.append(num)

lista1.sort()
print(f"Lista Original {lista1}")
lista2.sort()
print(f"Lista dos repetidos {lista2}")
lista3.sort()
print(f"Lista dos não repetidos {lista3}")
