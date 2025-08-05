nomes = []
for i in range(3):
    nome = input(f"Digite o {i+1}º nome: ")
    nomes.append(nome)


with open("nomes.txt", "w") as arquivo:
    for nome in nomes:
        arquivo.write(nome + "\n")
