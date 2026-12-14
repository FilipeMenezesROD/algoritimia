soma = 0
num = 1
while num >= 0:
    while True:
        try:
            num = int(input("Indique um número:\n"))
            if num == 0:
                break
            else:
                if num % 2 == 0:
                    soma = soma + num
            break
        except ValueError:
            print("Valor inválido. Insira um número inteiro.")

print(f"A soma dos valores positivos, pares, que indicou deu um total de: {soma}")