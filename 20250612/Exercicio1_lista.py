nova=[]
soma=0
maior=0
menor=999999
mult=1
while True:
    num= int(input("Digite um número inteiro(0 para sair)"))
    if num==0:
        break 
    nova.append(num)
    soma= soma+num
    if num > maior :
        maior = num
    if num < menor:
         menor = num
    mult= mult*num
print(nova)
print(soma)
print(mult)