n_tent = 3

while True:
    try:
        n_tent = 3
        preco = float(input("Insira o preço do produto (€): "))
        if preco > 0:
            desc = 0.10
            valor_desc = preco * desc

            print(f"Valor do desconto: {valor_desc:.2f}€")
            print(f"Preço final: {preco - valor_desc:.2f}€")
            break
        else:
            print("O valor tem que ser superior a zero.")
    except ValueError:
        print("Preço do produto: inválido.")
        while n_tent > 0:
            resp = input("Deseja repetir? (s-sim ou n-não): ").lower().strip()
            if resp == "s" or resp == "n":
                n_tent = 3  # repõe as 3 tentativas caso o utilizador acerte 's' ou 'n'
                break
            else:
                n_tent = n_tent - 1
                if n_tent > 0:
                    print(f"Resposta inválida. Restam {n_tent} tentativa(s).")
                else:
                    print("Resposta inválida. esperava-se s ou n.")

        if n_tent == 0:
            print("Não tendo respondido s ou n, damos por encerrado o programa.")
            break

        if resp == "n":
            print("Obrigado, volte sempre.")
            break
        elif resp != "s":
            print("Opção invalida")
            
# ==================== APONTAMENTOS ====================
# 1. n_tent = 3 (antes do while e dentro do try): Define o limite de 3 tentativas para responder 's' ou 'n'; colocá-lo também no início do try garante que, se o utilizador responder 's' e voltar a errar o preço mais tarde, comece novamente com 3 tentativas.
# 2. float(): Usado porque o preço pode ter cêntimos ("número quebrado", ex.: 4.5).
# 3. if preco > 0: Garante que não existem preços negativos nem iguais a zero; se for <= 0, entra no else e repete o ciclo principal.
# 4. :.2f na f-string: Formata o valor para aparecer sempre com 2 casas decimais (ex.: 0.45€ e 4.05€).
# 5. Primeiro break (dentro do if preco > 0): Encerra o ciclo principal quando o preço é válido e o cálculo é concluído.
# 6. except ValueError: Captura erros de conversão (ex.: quando o utilizador digita letras em vez de números) e avisa "Preço do produto: inválido." sem travar o programa.
# 7. .lower().strip(): .lower() converte para minúsculas ('S' -> 's') e .strip() remove espaços extras no início e no fim.
# 8. while n_tent > 0 (ciclo interno de resp): Repete a pergunta enquanto houver tentativas restantes (3, 2, 1).
#    - Se resp for 's' ou 'n': repõe n_tent = 3 e faz break para sair apenas do ciclo interno.
#    - Se for inválido: faz n_tent = n_tent - 1; se ainda restarem tentativas (n_tent > 0), mostra quantas faltam; se esgotarem, avisa que se esperava 's' ou 'n'.
# 9. if n_tent == 0: Se as 3 tentativas acabaram sem resposta válida ('s' ou 'n'), mostra a mensagem de encerramento e executa break para sair do ciclo principal e terminar o programa.
# 10. if resp == "n" / elif resp != "s": Se o utilizador escolher 'n', agradece e executa break para sair do ciclo principal. Se escolher 's', não há break aqui, então o ciclo principal volta a pedir o preço.