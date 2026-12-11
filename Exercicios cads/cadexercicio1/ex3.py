#ex3
nome = input ("insira o seu nome:\n").lower()
apelido = input ("introduza seu apelido:\n").lower()
nome_completo = nome + " " + apelido
while True: # isto é um ciclo infinito, ou seja, o programa vai pedir para inserir a idade até que o utilizador insira um valor válido
    #o while true é um ciclo infinito e por isso temos que o break para sair do ciclo quando o utilizador insira um valor válido
    try:
        idade = int(input("introduza a sua idade:\n"))
        if idade>=18 and idade<=67:
            break
        else:
            print("A idade tem que estar compreendida entre 18 e 67 anos.")
    except ValueError:
        print ("idade invalida.")
    except Exception:
        print("Ocorreu um erro.Tente Novamente")

print(f"O seu nome é {nome_completo.title()} e tem {idade} anos de idade.")
 
#o \n coloca o cursosr na linha devbaixo 
# o try e except é para caso o utilizador insira um valor inválido, o programa não dá erro e pede para inserir novamente.
#o try já está dentro do ciclo while True, por isso o programa continua a pedir para inserir novamente a idade caso o valor seja inválido ou fora do intervalo.
#o capitalize() ele coloca a 1º letra do texto em maiusuclas 
#title cada primeira letra da palvra em maisuculas 