###
'''a = 0
e = 0
nome1 = ['m','a','t','e','u','s']
nome2 = ['m','i','g','u','e','l']
nome3 = ['a','r','t','h','u','r']
for letra in nome1:
    if letra == 'a':
        a+= 1
    elif letra == 'e':
        e+=1
print(f"o nome1 {nome1} possui {a} e {e}")

a= 0
e= 0
for letra in nome2:
    if letra == 'a':
        a+= 1
    elif letra == 'e':
        e+=1
print(f"o nome1 {nome2} possui {a} e {e}")

a=0
e=0
for letra in nome3:
    if letra == 'a':
        a+= 1
    elif letra == 'e':
        e+=1
print(f"o nome1 {nome3} possui {a} e {e}")'''

###
'''nomes = []
n1=0
nota1 = []
n2 = 0
nota2 = []
media = []
situacao = []
for i in range(6):
    nomes.append(input("digite os nomes dos alunos"))
    print(i)
    n1 = float(input("nota do primeiro bimestre"))
    nota1.append(n1)
    n2= float(input("nota do segundo bimestre"))
    nota2.append(n2)
    media = (n1+n2)/2
    if media > 5.0:
        situação = "aprovado"
    else: situação ="reprovado"
    print(f"a situação do {nomes} é {situação}")'''

###
'''
vetores = [[3], [1], [2], [5], [10]]

n = len(vetores)
for i in range(n):
    for j in range(0, n - i - 1):
        if vetores[j] > vetores[j + 1]:
            vetores[j], vetores[j + 1] = vetores[j + 1], vetores[j]

print(vetores)
'''

