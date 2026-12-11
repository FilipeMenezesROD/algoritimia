# 8. Conversão de Euros para Dólares
while True:
    try:
        cotacao_dolar = float(input("Atualmente, 1 Dólar quantos euros são: €\n"))
        euros = float(input("Quantos euros quer converter:\n"))
        if cotacao_dolar <= 0:
            print("A cotação tem de ser maior que zero.")
            continue
        break  # sai do ciclo quando a cotação é válida (> 0) e os números foram convertidos
    except ValueError:
        print("Valor inválido. Insira números válidos.")
    except Exception:
        print("Ocorreu um erro. Tente novamente.")

dolares = euros / cotacao_dolar

print(f"Convertendo irá ficar com {dolares:.2f} dólares.")

# ==================== APONTAMENTOS ====================
# while True / try / break: sempre tem que ter quando for falar de números, pois podem colocar erros na digitação; o while True repete até acertar, o try protege contra erro e o break sai do ciclo quando o valor é válido.
# 1. float(input("...\n")): O \n coloca o cursor na linha de baixo; float() converte o texto do input() para decimal (aceita cotações e valores em euros com casas decimais, usando ponto, e também inteiros).
# 2. if cotacao_dolar <= 0 + continue: Impede cotação zero ou negativa; exibe o aviso e o continue volta ao início do while True para pedir novamente (evitando divisão por zero em euros / cotacao_dolar).
# 3. break: Encerra o ciclo assim que ambos os valores são numéricos e cotacao_dolar > 0.
# 4. except ValueError / except Exception: ValueError captura entradas inválidas (ex.: letras ou vírgula em vez de ponto) e Exception atua como rede de segurança para outros erros inesperados sem travar o programa.
# 5. dolares = euros / cotacao_dolar: Divide o montante em euros pela cotação de 1 dólar em euros para obter o valor equivalente em dólares.
# 6. print(f"... {dolares:.2f} dólares."): A f-string insere o resultado e :.2f formata com 2 casas decimais (ex.: 2.00), ideal para valores monetários.