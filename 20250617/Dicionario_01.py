tradutor = {
    "maça": "apple",
    "laranja":  "orange",
    "limão": "lime",
    "morango": "strawberry",
    "uva": "grape"
}
palavra = input("Digite uma palavra em português: ")
if palavra in tradutor:
    print("Tradução:", tradutor[palavra])
else:
    print("Essa palavra não está no dicionário.")