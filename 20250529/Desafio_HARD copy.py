altura = float(input("Digite a altura em centímetros:"))
largura = float(input("Digite a largura em centímetros:"))
comprimento = float(input("Digite o comprimento em centímetros:"))
consumo = float(input("Qual o consumo médio diário(em litros/dia):"))
capacidade = (altura * largura * comprimento) / 1000
autonomia = capacidade / consumo
if autonomia < 2:
    print(f"seu consumo é elevado, sua autonomia é de{autonomia}")
elif autonomia >= 2 and autonomia <= 7:
    print(f"seu consumo é moderado, sua autonomia e de {autonomia}")
else:
    print(f"seu consumo é reduzido, sua autonomia é de {autonomia}")    





