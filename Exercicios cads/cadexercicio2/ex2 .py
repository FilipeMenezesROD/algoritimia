#usando for

for x in range(21):
    
   # print(f"{x}", end="")
    print(f"{x}")  
    
    
    
    
    
    
    
    
                   
                    #apontamentos
   #print(f"{x}")         
   # o print automaticamente faz uma quebra de linha; para anular isso temos 
   #que definir o parametro "end" da função print
   
   
   
   
x = 0

while x <= 21:
    print(f"{x}", end=" ")
    x = x + 1

# ==================== APONTAMENTOS ====================
# 1. O enunciado exige um ciclo 'while' (e não 'for'). Criamos o contador x = 0 antes do ciclo.
# 2. Enquanto x <= 20, imprimimos x na mesma linha usando end=" " (com espaço entre os números).
# 3. NUNCA esquecer 'x = x + 1' dentro do while, senão o ciclo fica infinito a imprimir 0!