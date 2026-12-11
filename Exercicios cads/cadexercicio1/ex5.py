# 5. Área de um retângulo
while True:
    try:
        # float aceita tanto valores inteiros (3, 2) como decimais (3.5, 2.2)
        altura = float(input("Insira a altura do retângulo:(cm):\n"))
        largura = float(input("Insira a largura do retângulo:(cm):\n"))
        print(f"A aréa do rtangulo dá {alt*larg:.2f}cm.")
        break
    except ValueError:
        print("Medidas invalidas. Insira números válidos.")
    except Exception:
        print("Ocorreu um erro. Tente novamente.")

area = altura * largura

print(f"A área do retângulo é: {area}")

# ==================== APONTAMENTOS ====================
# 1. while True: Cria um ciclo contínuo que mantém o programa a pedir a altura e a largura até que ambos os valores sejam válidos.
# 2. try: Bloco de proteção onde colocamos a leitura e conversão dos números; se o utilizador escrever letras, o programa não dá erro vermelho e salta para o except.
# 3. input("...\n"): Lê o que o utilizador digita no teclado (sempre como texto/string). O \n coloca o cursor na linha de baixo antes da digitação.
# 4. float(): Converte o texto do input() para número decimal ("número quebrado"). Usamos float em vez de int porque medidas de altura e largura podem ter casas decimais (ex.: 3.5 e 2.2) e o float também aceita números inteiros (ex.: 3 e 2) sem erro.
# 5. break: Sai imediatamente do ciclo while True assim que tanto a altura como a largura forem convertidas para float com sucesso. (Se a altura funcionar mas a largura falhar, o break não é alcançado e o ciclo repete).
# 6. except ValueError: Captura especificamente erros de conversão de valor (ex.: digitar "abc" ou usar vírgula "3,5" em vez de ponto "3.5") e avisa o utilizador.
# 7. except Exception: Rede de segurança geral que apanha qualquer outro erro inesperado além de ValueError, evitando que o programa feche bruscamente.
# 8. area = altura * largura: Aplica a fórmula matemática da área do retângulo (altura vezes largura) usando o operador de multiplicação (*). Fica fora do ciclo para só calcular depois de os dois valores estarem validados.
# 9. print(f"A área do retângulo é: {area}"): Usa uma f-string (f"...") para inserir o valor calculado da variável {area} diretamente no texto exibido no ecrã.