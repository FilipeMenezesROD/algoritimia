numeros = []  # lista vazia
soma = 0
positivos = []
contador = 0

for x in range(5):
    while True:
        try:
            numeros.append(float(input(f"insira o {x+1}º número")))
            break
        except ValueError:
            print("Valor invalido")

numeros = [2, 4, 6, 5, 3]  # lista vazia
soma = 0
positivos = []
contador = 0

for x in range(5):
    if numeros[x] >= 0:
        positivos.append(numeros[x])
        soma = soma + numeros[x]
        contador = contador + 1
        # podemos usar a soma, mas também veremos o uso da função sum()

soma = sum(positivos)

print(f"Números positivos: {positivos}.\n")
print(f"Soma dos números positivos: {soma}.\n")
print(f"Média dos números positivos: {soma/contador}.\n")
print(f"Quantidade de números positivos: {contador}.\n")

# --- Comentários e apontamentos ---
# 1. `contador:0` foi corrigido para `contador = 0` (com `:` e sem `=`, a variável
#    não era criada e daria `NameError` ao fazer `contador + 1`).
# 2. A linha `numeros = [2, 4, 6, 5, 3]` sobrescreve tudo o que foi lido pelo
#    `input` no primeiro laço; se quiser usar os números digitados pelo utilizador,
#    remova essa atribuição.
# 3. `soma = sum(positivos)` recalcula a soma usando a função `sum()`, substituindo
#    o valor acumulado manualmente dentro do `for`.
# 4. Se todos os números forem negativos, `contador` ficará `0` e `soma/contador`
#    gerará `ZeroDivisionError` (convém proteger com `if contador > 0:`).