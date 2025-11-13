###
'''
n = 1
while n <=50:
    print(n)
    n +=1
'''
###
'''n = 50
while n >=1:
    print(n)
    n -=1'''

###
'''quantidade = int(input("digite o valor de quantidade"))
soma = 0
i =1
while i <= quantidade:
    numero = int(input("digite o valor de numero:"))
    soma += numero
    soma +=1
    
print(soma)'''

###
'''nota = int(input("digite o valor de nota"))
if nota<0 or nota>10:
    while nota<0 or nota>10:
        print("nota inválida")
        nota = int(input("qual o valor"))
print("nota válida")'''

###\
'''nota = float(input("digite o valor de:"))
soma = nota
conta_notas = 1
while nota>=0:
    nota = float(input("digite o valor de nota"))
    while nota>10:
        print("nota inválida")
        nota = float(input("digite o valor de:"))
    if nota>0:     
        soma+=nota
        conta_notas += 1
média = soma/conta_notas
print(média)'''

###
'''decisão = str(input("digite a palavra M para P.A e T para P.G"))
termo = int(input("digite o valor de termo:"))
passo = int(input("digite o valor de razão"))
quantidade = int(input("digite o valor de quantidade:"))
i = 0
while i <quantidade:
    print(termo)
    if decisão == "M":
        termo+=passo
        i += 1

while i <quantidade:
    print(termo)
    if decisão == "T":
        termo*=passo
        i +=1'''

###
'''número = int(input("digite o valor de número"))
a=0
b=1

for i in range(número):
    print(b)
    a,b=b,a+b'''

###


        
    




    
    

 

