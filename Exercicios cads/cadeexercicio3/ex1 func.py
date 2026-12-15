#1º as importaçoes, se houver

from math import pi
#2º as funçoes, se houver 
def menu():
    print("O que pretende calcular?")
print("*" * 30)
print("1 - Area do circulo")
print("2 - Perimetro do circulo")
print("3 - Diametro do circulo")
print("9 - sair")
print("*" * 30) 

def area (raio):
 Valor_area=pi*raio**2
 return Valor_area      

def perimetro(raio):
    return 2*pi*raio
    #criar uma funçao que faz um calculo sem retornar nao vale a pena
#aqui vamos criar outra funçao da area 

#3º definiçoes de variaveis, incialização, por exemplo, da variavel soma ou contador 

#4ºprogrma em si
menu()
while True:
    try:
        raio = float(input("Insira o valor do raio: "))
        break
    except ValueError:
        print("Valor invalido.")



while True:
    opcao = input("indique a (opção desejada 1,2 ou 3): ")
    if opcao not in ("1", "2", "3", "9"):
        print("Opção invalida")
    else:
        break

match opcao:
    case "1":
        print(f"A area do circulo dá {area(raio):.2f}")
    case "2":
        print(f"O perimetro do circulo dá  {perimetro(raio)}")
    case "3":
        print(f"O Diametro do circulo dá {2*raio}")
    case _: #caso o _ qualquer  aqui ficara opcao invalida obrigado volte sempre, mas nesse caso se nao tiver o while true(ciclo) esse _ seria o else
        print("Obrigado, Volte sempre")

#

#executa o equivalente a um procedimento noutras linguagens de programaçao 