# 1. Sucessor e antecessor
while True: # ciclo infinito até receber um número inteiro válido
    try:
        # \n coloca o cursor na linha de baixo; int() converte o texto para número inteiro
        numero = int(input("Insira um número:\n"))
        break # sai do ciclo assim que a conversão funciona
    except ValueError:
        print("Valor inválido. Insira um número inteiro.")
    except Exception:
        print("Ocorreu um erro. Tente novamente.")

# Sucessor é o número seguinte (+1) e antecessor é o anterior (-1)
sucessor = numero + 1
antecessor = numero - 1

print(f"O número inteiro introduzido foi: {numero}")
print(f"O seu sucessor é {sucessor} e o seu antecessor é {antecessor}!")