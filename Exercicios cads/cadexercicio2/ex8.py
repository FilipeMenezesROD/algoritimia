soma = 0
contador = 0

while soma < 20:
    contador = contador + 1
    while True:
        try:
            valor = float(input(f"indique o {contador}º valor:\n"))
            break
        except ValueError:
            print("Valor invalido. Insira um número (inteiro ou real).")
        except Exception:
            print("Ocorreu um erro. Tente novamente.")
            
    soma = soma + valor
            
print (f" Já atingiu os 20 valores.Ao todo totalizou {soma:g}")
            
            
            # ==================== APONTAMENTOS ====================
# while True / try / break: sempre tem que ter quando for falar de números, pois podem colocar erros na digitação.
# 1. float(): usado porque o enunciado pede números "inteiros ou reais" (aceita ex.: 7, 4.5, etc.).
# 2. soma = 0 e while soma < 20: o ciclo continua a pedir valores enquanto a soma ainda não atingiu 20; quando chega a 20 ou mais (como 21), o ciclo para sozinho.
# 3. contador = 0: incrementa 1 a cada volta para mostrar "1º valor", "2º valor", "3º valor", tal como no exemplo.
# 4. {:g} na f-string: mostra o total de forma limpa (ex.: 21 se for inteiro exato, ou 20.5 se tiver decimal), sem ficar sempre com .0 quando não há casas decimais.
# 5. eu boeie e coloquei o "soma = soma + valor" e  coloquei fora da casinha do primeiro while, ou seja o programa descia direto do "print (f" Já atingiu os 20 valores.Ao todo totalizou {soma:g}")"
# 5.1 ai fica no ciclo infinito, por causa do espaço "print (f" Já atingiu os 20 valores.Ao todo totalizou {soma:g}")"