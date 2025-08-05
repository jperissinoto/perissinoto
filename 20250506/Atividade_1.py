letra = (input("Digite uma letra ou um símbolo")).lower()
vogal = ['a','e','i','o','u']
consoante =  ['q', 'w', 'r', 't', 'y','p', 's', 'd', 'f', 'g', 'h', 'j', 'k', 'l', 'z', 'x', 'c', 'v', 'b', 'n', 'm']
if letra in vogal:
    print("Esta letra é vogal")
elif letra in consoante:
    print("Esta letra é consoante")
else:
    print("Não é uma letra, é um símbolo")