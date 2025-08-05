arquivo = open('nomes.txt', 'r')
linhas = arquivo.readlines()
for i, linha in enumerate(linhas, start=1):
    print(f'{i}:{linha.strip()}')
    arquivo.close()
    arquivo = open('nomes.txt', 'r')
    with open('nomes2.txt', 'a') as arquivo2:
        arquivo2.write(linha.strip() + '\n')
        print('Fim do programa')
        arquivo.close()
