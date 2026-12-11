pares = 0 
impares = 0

for i in range(1,6):
    while True:
        try:
            num =input(input(f"Insira o {i}ª valor:\n"))
            break
        except ValueError:
            print("Valor invalido. Insira um número inteiro")
        except Exception:
            print("Ocorreu um erro. Tente novamente.")
            
            if num % 2 == 0:
                pares = pares + 1
            else: 
                impares = impares + 1
                
print(f"Inseriu {pares} valores pares e {impares} valores impares.")


# ==================== APONTAMENTOS ====================
# 1. range(1, 6) garante exatamente 5 leituras (1º ao 5º valor).
# 2. 'num % 2 == 0' verifica se o resto da divisão por 2 é zero (número par); no 'else' entra qualquer ímpar.
# 3. Em python sempre devemos ter cuidadon com os espaços, por exemplo linha 19 estava distante da linha 4 = for, pois o print(f"Inseriu {pares} valores pares e {impares} valores impares.")
#3.1: pois se nao tiver na mesma casa que o for, ele nao dara certo, se nao achara que o print´é um comando separado.