while True:
        try:
            preco = float(input("insira o preço do produto(€):"))
            if preco > 0:
                desc = 0.10
                valor_desc = preco * desc

                print(f"Valor do desconto: {valor_desc:.2f}€")
                print(f"Preço final: {preco - valor_desc:.2f}€")
                break
            else:
                print("O valor tem que ser superior a zero.")
        except ValueError:
            print("Valor Invalido")
            
            resp=input("Deseja repetir? (s-sim ou n-não)")
            if resp=="n":
                print("Obrigado, volte sempre.")
                break#termina o 1ºciclo while

# apontamentos
# O float é usado para números decimais.
# A vírgula separa parâmetros, enquanto o ponto separa a parte decimal.