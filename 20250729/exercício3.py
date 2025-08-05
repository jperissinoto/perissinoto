pasta="nomes.txt"
copia="copia.txt"
print("Nomes do arquivo: pasta.txt \n")
with open(pasta, "r") as arquivo:
    conteudo = arquivo.read()
with open(copia, "a") as arquivo:
    arquivo.write(f"{conteudo}")
print("Conteúdo copiado para copia.txt")