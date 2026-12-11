# Exercício (Caderno 2 - Ex. 1): Soma da sequência 1+4+7+10+13+16+19
# soma = 0
# texto = ""

# range(1, 20, 3): começa em 1, vai até antes de 20, somando 3 a cada volta -> 1, 4, 7, 10, 13, 16, 19
# for x in range(1, 20, 3):
#     soma = soma + x
#     if x + 3 > 20:
#         texto = texto + f"{x}"
#     else:
#         texto = texto + f"{x} + "

# print(f"{texto} = {soma}")


#versao dinamica

soma = 0
texto = ""

while True:
    try:
        limite = int(input("indique o valor limite:"))
        if limite <= 1:
            print("indique um valor superior a 1.")
        else:
            break
    except ValueError:
        print("Valor invalido")

for x in range(1, limite, 3):
    soma = soma + x
    if x + 3 >= limite:
        texto = texto + f" {x}"
    else:
        texto = texto + f" {x} +"

print(f"{texto} = {soma}")

# Apontamentos da correcao:
# 1. O 'for' foi movido para fora do 'while True' (apos o 'break') para nao ficar preso ao bloco de validacao de entrada.
# 2. Adicionada 'soma = soma + x' dentro do 'for' para acumular a soma real (antes ficava sempre em 0).
# 3. Troca de 'x + 3 > 20' por 'x + 3 >= limite' para acompanhar o limite dinamico digitado pelo usuario.
# 4. Corrigida a atribuicao duplicada 'texto= texto=texto+...' e colocado o 'print' fora do 'for' para exibir o resultado final.