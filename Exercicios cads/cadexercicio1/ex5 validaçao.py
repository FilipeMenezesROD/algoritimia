# 5. Pedido altura e validaçao
while True:
    try:
        # float aceita tanto valores inteiros (3, 2) como decimais (3.5, 2.2)
        altura = float(input("Insira a altura do retângulo:(cm):\n"))
        break  # sai do ciclo da altura assim que o valor numérico é válido
    except ValueError:
        print("Medidas invalidas.")

# pedido largura e sua validaçao
while True:
    try:
        # float aceita tanto valores inteiros (3, 2) como decimais (3.5, 2.2)
        largura = float(input("Insira a largura do retângulo:(cm):\n"))
        break  # sai do ciclo da largura assim que o valor numérico é válido
    except ValueError:
        print("Medidas da largura invalidas.")

print(f"A área do retângulo dá {altura * largura:.2f}cm.")

# ==================== APONTAMENTOS ====================
# 1. Primeiro while True + try + float(): Pede a altura em cm e tenta converter para float (número decimal, aceitando também inteiros).
# 2. break no primeiro ciclo: Só é executado quando a altura é convertida sem erro; encerra o ciclo da altura e avança para o da largura.
# 3. except ValueError no primeiro ciclo: Se o utilizador digitar texto inválido (ex.: "abc"), mostra "Medidas invalidas." e repete o ciclo da altura. (Um break antes do print impediria o print de rodar).
# 4. Segundo while True + try + float(): Cria um ciclo próprio para a largura usando a variável 'largura' (e não 'altura', para não apagar o primeiro valor).
# 5. break no segundo ciclo: Sai do ciclo da largura quando o valor numérico é válido.
# 6. except ValueError no segundo ciclo: Se a largura for inválida, mostra "Medidas da largura invalidas." e repete apenas o pedido da largura (sem obrigar a redigitar a altura).
# 7. print(f"... {altura * largura:.2f}cm.") fora do ciclo: Multiplica 'altura' por 'largura' após ambas estarem validadas e o :.2f formata o resultado com 2 casas decimais.