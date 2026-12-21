# 3. Função que recebe uma lista de números e retorna a média
def calcular_media(lista_numeros):
    if len(lista_numeros) == 0:
        return 0
    return sum(lista_numeros) / len(lista_numeros)


# Programa principal: pede quantos valores vão entrar na lista e lê cada um
while True:
    try:
        qtd = int(input("Quantos valores numéricos quer inserir na lista?\n"))
        if qtd > 0:
            break
        else:
            print("A quantidade deve ser maior que zero.")
    except ValueError:
        print("Valor inválido. Insira um número inteiro.")
    except Exception:
        print("Ocorreu um erro. Tente novamente.")

valores = []
for i in range(1, qtd + 1):
    while True:
        try:
            num = float(input(f"Insira o {i}º valor:\n"))
            valores.append(num)
            break
        except ValueError:
            print("Valor inválido. Insira um número válido.")
        except Exception:
            print("Ocorreu um erro. Tente novamente.")

media = calcular_media(valores)
print(f"Lista inserida: {valores}")
print(f"A média dos valores é: {media:.2f}")

# ==================== APONTAMENTOS ====================
# 1. def calcular_media(lista_numeros): recebe uma lista como parâmetro e usa return para devolver a média a quem chamou a função (diferente de print, que só mostra no ecrã).
# 2. sum(lista_numeros) / len(lista_numeros): sum() soma todos os elementos da lista e len() devolve quantos elementos existem; a divisão / calcula a média.
# 3. valores = [] e .append(num): cria uma lista vazia e adiciona cada número validado no fim dela a cada volta do for i in range(1, qtd + 1):.
# 4. media = calcular_media(valores): guarda o valor retornado pela função numa variável para depois exibir com :.2f.