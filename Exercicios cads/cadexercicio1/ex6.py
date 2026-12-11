# 6. Salário líquido (sem IRS)
TAXA_SS = 0.11
# constante em maiúsculas por convenção

while True:
    try:
        # float porque valor hora pode ter casas decimais
        valor_hora = float(input("Insira o valor hora: €\n"))
        if valor_hora <= 0:
            print("O valor tem que ser superior a 0€.")
        else:
            break
    except ValueError:
        print("Valor por hora invalido.")

# obter número de horas trabalhadas
while True:
    try:
        n_horas = int(input("indique o nª de horas trabalhadas: (h)\n"))
        if n_horas <= 0:
            print("Valor de horas invalido.")
        elif n_horas < 140:
            print("Atenção: o trabalhador fez menos de 140h.")
            break
        else:
            break
    except ValueError:
        print("Valor invalido.")

salario_bruto = valor_hora * n_horas
desconto_ss = salario_bruto * TAXA_SS
salario_liquido = salario_bruto - desconto_ss

print(f"Salário Liquido: {salario_liquido:.2f} €")
print("*" * 30)
print(
    f"Salario Bruto: {salario_bruto:.2f} €\n"
    f"Desconto para seg.Social: {desconto_ss:.2f} €\n"
    f"Salario Liquido: {salario_liquido:.2f} €"
)

# ==================== APONTAMENTOS ====================
# while True / try / break: sempre tem que ter quando for falar de números, pois podem colocar erros na digitação; o while True repete até acertar, o try protege contra erro e o break sai do ciclo quando o valor é válido.
# 1. TAXA_SS = 0.11: Constante (em MAIÚSCULAS por convenção) para os 11% da SS; ignoramos o IRS conforme o enunciado.
# 2. Validação do valor_hora e n_horas: float() aceita decimais no valor hora e int() lê horas inteiras; ambos bloqueiam valores <= 0 para não gerar resultados negativos ou inválidos.
# 3. :.2f na f-string: formata números decimais com 2 casas decimais; se faltar o número depois do ponto (ex.: {:.}), dá ValueError ("Format specifier missing precision").
# 4. Nomes exatos das variáveis (case-sensitive): Python distingue maiúsculas e minúsculas (desconto_ss é diferente de desconto_SS, que causaria NameError), e o resultado deve ser número (float/int) e não tuple, senão :.2f gera TypeError.
# 5. print("*" * 30) e \n: repete o asterisco 30 vezes como separador visual e \n quebra a linha dentro da f-string para organizar o resumo final.