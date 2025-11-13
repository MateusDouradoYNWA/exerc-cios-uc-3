'''senha = str(input("qual é a senha: "))
while senha:
    if senha == "senac123" or senha == "Senac123":
        print("bem vindo")
        break
    else:
        print("acesso negado")
        break'''




'''contador = 0
while contador != 10:
    contador +=1
    print(contador)'''




'''número = int(input("digite o valor de número"))
if número % 2 == 0 :
    print("número par")
else:
    print("número impar")'''



'''numero = int(input("digite o valor de numero: "))
if numero <18:
    print("acesso negado")
else:
    print("acesso libertado")'''


'''numero = int(input("digite o valor do numero"))
soma = 0
while numero !=0:
    soma = numero + soma
    numero = int(input("digite o valor de número"))
print(soma)'''


'''nota = int(input("digite o valor de nota: "))
if 0 <= nota <= 10:
    print("nota registrada")
else:
    print("nota não registrada")'''



'''numero = int (input("digite um numero :"))
def imparoupar(numero):
    divisao = numero % 2 
    if divisao == 0 : print("numero par")
    else: print("numero impar")

print(imparoupar(numero))'''


'''def saudacao(nome):
    return(f"Olá {nome}, seja bem vindo!")

print(saudacao("Mateus"))'''

'''def jogodeadivinhação():
    base = int(input("Digite qualquer número para iniciar o jogo: "))
    numero_secreto = (base * 7 + 3) % 10 + 1
    tentativa = 0
    while tentativa != numero_secreto:
        tentativa = int(input("Digite seu palpite: "))

        if tentativa < numero_secreto:
            print("Tente um número MAIOR!")
        elif tentativa > numero_secreto:
            print("Tente um número MENOR!")
        else:
            print("Parabéns! Você acertou o número secreto!")

print(jogodeadivinhação())'''



'''def i(idade):
    if i(idade) >=18:
        print("maior de idade")
    else:
        print("menor de idade")
i(18)'''


'''nota1 = float(input("qual foi sua nota no primeiro bimestre ?"))
nota2 = float(input("qual foi sua nota no segundo bimestre ?"))
def media(nota1,nota2):
    media = (nota1+nota2)/2
    if media >= 7.0 : print("aprovado")
    elif media <= 6.9 and media >= 5.0 : print("recuperação")
    else : print("reprovado")

print(media(nota1,nota2))'''


'''def criarsenha():
    print("Criação de Senha")
    print("A senha deve ter pelo menos 1 letra maiúscula e 1 número.\n")
    while 1: 
        senha = input("Digite sua senha: ")
        tem_maiuscula = 0
        tem_numero = 0
        i = 0
        while i < len(senha):
            c = senha[i]
            if c >= 'A' and c <= 'Z':
                tem_maiuscula = 1
            if c >= '0' and c <= '9':
                tem_numero = 1
            i = i + 1
        if tem_maiuscula == 1 and tem_numero == 1:
            print(" Senha criada com sucesso!")
            break
        else:
            print(" Senha inválida. Tente novamente.\n")
print(criarsenha())'''



'''def dizer_ola():
    print("Olá! Seja bem-vindo!")
def calcular_media():
    print(" Cálculo de Média")
    n1 = float(input("Digite a primeira nota: "))
    n2 = float(input("Digite a segunda nota: "))
    media = (n1 + n2) / 2
    print("A média é:", media, )
def menu():
    opcao = 0

    while opcao != 3:
        print("===== MENU PRINCIPAL =====")
        print("1 - Dizer Olá")
        print("2 - Calcular Média")
        print("3 - Encerrar")
        opcao = int(input("Escolha uma opção: "))

        if opcao == 1:
            dizer_ola()
        elif opcao == 2:
            calcular_media()
        elif opcao == 3:
            print(" Saindo do programa... Até logo!")
        else:
            print("Opção inválida! Tente novamente.")
menu()'''





