# 2. Função que recebe dois valores numéricos e escreve o maior no ecrã
def mostrar_maior(num1, num2):
    if num1 > num2:
        print(f"O maior valor é: {num1:g}")
    elif num2 > num1:
        print(f"O maior valor é: {num2:g}")
    else:
        print(f"Os dois valores são iguais: {num1:g}")


# Programa principal (leitura com validação e chamada da função)
while True:
    try:
        a = float(input("Insira o 1º valor numérico:\n"))
        b = float(input("Insira o 2º valor numérico:\n"))
        break
    except ValueError:
        print("Valor inválido. Insira números válidos.")
    except Exception:
        print("Ocorreu um erro. Tente novamente.")

mostrar_maior(a, b)

# ==================== APONTAMENTOS ====================
# 1. def mostrar_maior(num1, num2): define uma função com dois parâmetros (num1 e num2) que recebem os valores quando a função é chamada.
# 2. if / elif / else dentro da função: compara os dois números para descobrir qual é maior ou se são iguais, e imprime diretamente no ecrã (o enunciado pede para escrever no ecrã, não para retornar).
# 3. float() com while True / try / break: aceita inteiros ou decimais e evita erro se alguém digitar letras; o break sai do ciclo quando ambos são válidos.
# 4. mostrar_maior(a, b): chama a função passando os dois valores lidos como argumentos.