nome = (input("Digite seu nome"))
nota =float(input("Digite sua nota"))
if nota>=10:
    print("Excelente")
elif nota>=8:
    print("Bom")
elif nota>=7:
    print("Satisfatório")
elif nota>=5:
    print("Ruim")
elif nota>=0:
    print("Péssimo")          
else:
    print("Mais que Péssimo")      