contador = 0
matriz = [[1,5,15,3],
          [0,7,8,4],
          [12,11,6,9],
          [15,90,23,0]]

for i in range(len(matriz)):
    for j in range(len(matriz)):
        if matriz [i] [j] >10 :
            contador+=1
print(contador)




