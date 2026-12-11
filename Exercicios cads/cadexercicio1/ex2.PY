# 2. Soma e média de dois inteiros
while True:
    try:
        num1 = int(input("Insira o 1º número:\n"))
        num2 = int(input("Insira o 2º número:\n"))
        break  # sai do ciclo apenas quando os dois números inteiros são válidos
    except ValueError:
        print("Valor inválido. Insira apenas números inteiros.")
    except Exception:
        print("Ocorreu um erro. Tente novamente.")

soma = num1 + num2
media = soma / 2

print(f"Valor da soma: {soma}")
print(f"Valor da média: {media}")

# Porquê: int() garante soma matemática em vez de concatenar texto (como "6" + "4" = "64").
# A divisão / devolve float (10 / 2 = 5.0), e o break garante que só avançamos para os cálculos com os dois valores convertidos.u