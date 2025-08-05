contato={}
while True:
    nome=input("Digite o nome que queira (ou 'fim' para sair):")
    if nome=="fim":
        break
    telefone=float(input("Digite o numero de telefone:"))
    email=input("Digite o email:")
    contato[nome]=[telefone,email]
for nome,(telefone, email) in contato.items():
    print(f" Nome:{nome} | Telefone: {telefone} | Email: {email} .")

