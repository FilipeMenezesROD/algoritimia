import statistics as st #importaçao da biblioteca statistics, que sera conhecido no resto do ficheiro como "st"

numeros = []
positivos = []


for x in range(5):
    while True:
        try:
            numeros.append(float(input(f"insira o {x+1}º número:")))
            if numeros[x] > 0:
                positivos.append(numeros[x])
              
            break
        except ValueError:
            print("Valor invalido.")
print(f"Os valores positivos são: {positivos}.\nA Média dá {st.mean(positivos):.2f}")