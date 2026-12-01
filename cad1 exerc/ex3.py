#ex3
nome = input ("insira o seu nome:\n")
apelido = input ("introduza seu apelido:\n")
try:
    
 idade=int(input("introduza a sua idade:\n"))

except:ValueError
    
print("idade inválida.")

idade=int(input("introduza a sua idade:\n"))

#o \n coloca o cursosr na linha devbaixo 

nome_completo = nome + "" + apelido
print(f"O seu nome é {nome_completo} e tem {idade} anos de idade.")