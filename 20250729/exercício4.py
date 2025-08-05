def salvar_alunos():
    with open("20250729\\alunos.txt", "a") as arquivo:
        while True:
            nome = input("Digite o nome do aluno (ou 'sair' para sair): ")
            if nome.lower() == "sair":
                break
            nota = input("Digite a nota final do aluno: ")
            arquivo.write(nome + " = " + nota + "\n")
            print("Aluno salvo com sucesso!")

salvar_alunos()


                                

