numeros = []  #lista vazia
soma = 0

# range(5) gera i = 0, 1, 2, 3, 4 -> por isso usamos {i+1}º para mostrar 1º ao 5º
for i in range(5):
    while True:
        try:
            num = float(input(f"Insira o {i+1}º valor\n"))
            break
        
        except ValueError:
            print("Valor inválido. Insira um número válido.")

    if num >= 0:
        numeros.append(num)
        soma = soma + num
    else:
        print("Insira apenas valores positivos.")

print("os números positivos somados foram:")
for n in numeros:
    # Mostra sem '.0' se o número for inteiro (ex.: 3.0 -> 3)
    if n.is_integer():
        print(int(n))
    else:
        print(n)

print(f"A soma dos valores positivos dá: {int(soma) if soma.is_integer() else soma}")

if len(numeros) > 0:
    media = soma / len(numeros)
    print(f"A média dos valores positivos dá: {media}")
else:
    print("Não foram inseridos números positivos.")

# ==================== APONTAMENTOS ====================
# 1. 'numeros = []' é a lista (array) onde guardamos apenas os valores >= 0 usando numeros.append(num).
# 2. Usamos range(5) e {i+1}º no input para mostrar 1º, 2º, 3º, 4º e 5º valor (já que i começa em 0).
# 3. Usamos float() porque o enunciado aceita números inteiros ou reais (ex.: -2.5).
# 4. 'if num >= 0:' inclui o 0 tal como aparece no output da consola do enunciado (3, 2, 0, 1 -> soma 6 e média 6 / 4 = 1.5).
# 5. 'len(numeros)' devolve quantos elementos foram guardados na lista; o 'if len(numeros) > 0:' evita divisão por zero.
# 6.  >= significa "maior ou igual a"