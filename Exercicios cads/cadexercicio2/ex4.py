while True:
    try:
        num = int(input("Indique o número para o qual deseja ver a tabuada:\n"))
        break
    except ValueError:
        print("Valor inválido. Insira um número inteiro.")
    except Exception:
        print("Ocorreu um erro. Tente novamente.")

print(f"Tabuada dos {num}")

for x in range(1, 11):
    print(f"{num} x {x} = {num * x}")
        
        
        # ==================== APONTAMENTOS ====================
# 1. while True / try / except protege contra entradas não inteiras.
# 2. range(1, 11) gera os valores de 1 a 10 (o limite superior 11 não entra).
# 3. {num * x} faz a multiplicação diretamente dentro da f-string em cada volta.
# 4. Step é o 1
# 5. = 