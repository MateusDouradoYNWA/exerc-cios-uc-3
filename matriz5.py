matriz = [[2,0,0,0,0],
          [0,0,0,0,0],
          [0,0,12,0,0],
          [0,0,11,0,0],
          [0,0,0,0,0]]       
número = int(input("digite o valor de número"))
posicao_l = "Não encontrado"
posicao_c = "Não encontrado"
for i in range(len(matriz)):
    for j in range(len(matriz)):
        if matriz [i] [j] == número:
            posicao_l = i
            posicao_c = j
print(posicao_l, posicao_c)