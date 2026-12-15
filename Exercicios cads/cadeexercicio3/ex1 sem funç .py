from math import pi

while True:
    try:
        raio = float(input("Insira o valor do raio: "))
        break
    except ValueError:
        print("Valor invalido.")

print("O que pretende calcular?")
print("*" * 30)
print("1 - Area do circulo")
print("2 - Perimetro do circulo")
print("3 - Diametro do circulo")
print("9 - sair")
print("*" * 30)

while True:
    opcao = input("indique a (opção desejada 1,2 ou 3): ")
    if opcao not in ("1", "2", "3", "9"):
        print("Opção invalida")
    else:
        break

if opcao == "1":
    print(f"A area do circulo dá {pi*raio**2}")
elif opcao == "2":
    print(f"O perimetro do circulo dá {2*pi*raio}")
elif opcao == "3":
    print(f"O Diametro do circulo dá {2*raio}")
else:
    print("Obrigado, Volte sempre")
