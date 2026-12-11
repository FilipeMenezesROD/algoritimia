SENHA_CORRETA = "1234"

tentativas = 0

print("insire a sua senha meu amigo.")

while True:
    senha = input("Senha:\n")

    if senha == SENHA_CORRETA:
        print("acesso permitido. Obrigado.")
        break

    tentativas += 1

    if tentativas >= 3:
        print("Acesso bloqueado após 3 tentativas.")
        break

    print("Senha incorreta. tente novamente.")
      
      
      # ==================== APONTAMENTOS ====================
# 1. Guardamos SENHA_CORRETA = "1234" como string (str), pois o input() devolve texto — assim aceita zeros à esquerda ou letras sem erro.
# 2. Enquanto 'senha == SENHA_CORRETA' for falso, entra no 'else' e volta a pedir a senha.
# 3. uma coisa que foi colocada foi a criaçao de erros tipo, apos encerrar em:
# print("acesso permitido. Obrigado.") 
#  break
# iniciei uma nova parte, do  tentativas += 1, para ter um limite de 3 tentativas ao usuario. ai no fim continua o final da print "senha incorreta"
   