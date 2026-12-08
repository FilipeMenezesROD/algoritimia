# 6. Salário líquido (sem IRS)
TAXA_SS = 0.11 
# constante em maiúsculas por convenção

while True:
    try:
        # float porque valor hora e horas podem ter casas decimais
        valor_hora = float(input("Insira o valor hora: €\n"))
        horas_trabalho = float(input("Insira o número de horas de trabalho: h\n"))
        break
    except ValueError:
        print("Valor inválido. Insira números válidos.")
    except Exception:
        print("Ocorreu um erro. Tente novamente.")

salario_bruto = valor_hora * horas_trabalho
desconto_ss = salario_bruto * TAXA_SS
salario_liquido = salario_bruto - desconto_ss

print(f"Salário liquido: {salario_liquido} €")