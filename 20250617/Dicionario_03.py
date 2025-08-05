lista={}
media=0
for i in range(3):
    nome=str(input("Digite o nome do aluno: "))
    nota=float(input("Digite a nota do aluno: "))
    lista[nome]=nota
    media+=nota
for chave,valor in lista.items():
    print(f"Aluno: {chave} - Nota: {valor}")
print(f"A media da turma é {media/3:.2f}")  