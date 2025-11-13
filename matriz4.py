matriz = [[0]*5]*5

for i in range(len(matriz)):
    for j in range(len(matriz)):
        if i == j:
            matriz[i][j] =1
print(matriz)
