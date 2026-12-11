#Programa que analise os números de 0 a 100 e mostre todos os números divisiveis por 4.

contador = 0

print("Números divisíveis por 4, até ao limite do nº 100:")

for x in range(0, 101):
    if x % 4 == 0:
        print(f"{x}", end=" ")
        contador = contador + 1


print(f"\Ao todo foram encontrados {contador} nºs divisiveis por 4.")

# ==================== APONTAMENTOS ====================
# 1. range(0, 101) vai de 0 até 100 inclusive (o stop 101 nunca é incluído).
# 2. O operador % (resto da divisão): se 'x % 4 == 0', x é divisível por 4.
# 3. 'contador = contador + 1' conta quantos valores passaram na condição (26 números).
# 4. O print() vazio muda de linha após terminar a impressão horizontal com end=" ".