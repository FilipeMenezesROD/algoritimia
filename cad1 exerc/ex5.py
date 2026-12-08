# 5. Área de um retângulo
while True:
    try:
        # float aceita tanto valores inteiros (3, 2) como decimais (3.5, 2.2)
        altura = float(input("Insira a altura do retângulo:\n"))
        largura = float(input("Insira a largura do retângulo:\n"))
        break
    except ValueError:
        print("Valor inválido. Insira números válidos.")
    except Exception:
        print("Ocorreu um erro. Tente novamente.")

area = altura * largura

print(f"A área do retângulo é: {area}")

                                      #apontamentos#
                       
# O float podemos dizer que é um número decimal, ou seja, com vírgula. O int é um número inteiro, sem vírgula.
#O integer ele é um número inteiro, ou seja, sem vírgula. O float é um número decimal, ou seja, com vírgula.
#sempre deveos ter a validaçao pois se o cliente colocar letra o trem crash tudo