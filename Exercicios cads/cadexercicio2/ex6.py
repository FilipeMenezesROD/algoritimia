positivos = []
soma_pos = 0

for i in range(1,6):
    while True: 
        try:
            num = float(input(f"Insira o {i}º valor\n"))
            break
        except ValueError:
            print("valor invalido.um número válido.")
            
            if num > 0:
                positivos.append(num)
                soma_pos = soma_pos + num 
                
                print("os números positivos somados foram:")
                for p in positivos:
                    if p.is_integer():
                        print(int(p))
                    else:
                        print(p)
                        
                        print(f"A soma dos valores postivos dá:{int(soma_pos) if soma_pos.is_integer() else soma_pos}")
                        if len(positivos) > 0:
                            media = soma_pos / len (positivos)
                            print(f" A media dos valores positivos dá: {media}")
                        else:
                            print("Não foram inseridos números positivos.")
                            
                            # ==================== APONTAMENTOS ====================
# 1. Usamos float() porque o enunciado aceita números inteiros ou reais (ex.: -2.5).
# 2. positivos.append(num) adiciona cada positivo à lista; len(positivos) devolve quantos números positivos foram guardados.
# 3. Nota sobre o output da consola da formadora: no exemplo do PDF (6 / 4 = 1.5), o 0 também foi incluído com 'num >= 0'. Se usares 'num > 0', conta apenas os estritamente maiores que zero.
# 4. Arrays rm python não temos arrays 