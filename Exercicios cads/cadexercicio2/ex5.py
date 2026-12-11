while True:
    try:
        num = int(input("Indique o tamanho do lado do quadrado:\n"))
        if num <= 0:
            print("O tamanho deve ser superior a 0.")
        else:
            break
    except ValueError:
        print("Valor inválido. Insira um número inteiro.")
    except Exception:
        print("Ocorreu um erro. Tente novamente.")

# Ciclo externo: percorre cada linha do quadrado
for linha in range(num):
    # Ciclo interno: imprime os asteriscos da mesma linha sem mudar de linha
    for coluna in range(num):
        print("*", end="")
    print()  # muda de linha no final de cada fila

# ==================== APONTAMENTOS ====================
# 1. 'while True / try / except' garante que 'num' é um número inteiro e maior que 0.
# 2. Ciclos aninhados ('for' dentro de 'for'): o 'for linha' controla quantas filas existem; o 'for coluna' desenha cada '*' lado a lado usando end="".
# 3. O print() vazio após o ciclo interno faz a quebra de linha para começar a próxima fila (com num = 3, faz 3 filas de '***').
# 4. Atalho em Python: cada linha também pode ser escrita numa única linha com print("*" * num).