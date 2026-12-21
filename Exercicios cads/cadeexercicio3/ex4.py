# 4. Função que desenha uma linha de * recebendo o número como argumento
def desenhar_linha(n):
    if n > 0:
        print("*" * n)
    else:
        print("Número inválido para desenhar asteriscos.")


# Programa principal: reproduz o padrão 3, 5, 7, 5, 3
for qtd in [3, 5, 7, 5, 3]:
    desenhar_linha(qtd)

# ==================== APONTAMENTOS ====================
# 1. def desenhar_linha(n): define a função com o parâmetro n (quantidade de *).
# 2. "*" * n: em Python, multiplicar uma string por um inteiro repete o texto n vezes (ex.: "*" * 3 -> "***").
# 3. if n > 0: evita desenhar linhas vazias ou com valores inválidos.
# 4. for qtd in [3, 5, 7, 5, 3]: chama a função para cada linha do padrão pedido (3, 5, 7, 5, 3).