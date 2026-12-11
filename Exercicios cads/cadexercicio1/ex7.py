# 7. Consumo médio (Km por litro)
while True:
    try:
        litros = float(input("Litros gastos de combustíveis: L\n"))
        km = float(input("Kilómetros percorridos: Km\n"))
        if litros <= 0:
            print("Os litros devem ser maiores que zero.")
            continue
        break  # sai do ciclo quando os valores são numéricos e litros > 0
    except ValueError:
        print("Valor inválido. Insira números válidos.")
    except Exception:
        print("Ocorreu um erro. Tente novamente.")

consumo_medio = km / litros

print(f"Consumo médio ((N°) de Km por litro de combustível): (Km/L) {consumo_medio}")

# ==================== APONTAMENTOS ====================
# while True / try / break: sempre tem que ter quando for falar de números, pois podem colocar erros na digitação; o while True repete até acertar, o try protege contra erro e o break sai do ciclo quando o valor é válido.
# 1. float(input("...\n")): O \n desce uma linha; float() converte o texto do input() para decimal (aceita valores com casas decimais e também inteiros, como 8 e 110).
# 2. if litros <= 0 + continue: Impede litros zero ou negativos; mostra o aviso e o continue salta para o início do while True para pedir de novo (evitando divisão por zero em km / litros).
# 3. break: Sai do ciclo assim que os dois valores são numéricos e litros > 0.
# 4. except ValueError / except Exception: ValueError apanha texto inválido (ex.: letras ou vírgula em vez de ponto) e Exception funciona como rede de segurança para outros erros inesperados sem travar o programa.
# 5. consumo_medio = km / litros: Aplica a fórmula do enunciado (quilómetros percorridos a dividir pelos litros gastos) fora do ciclo.
# 6. print(f"... {consumo_medio}"): Usa f-string para mostrar o resultado calculado em Km/L.