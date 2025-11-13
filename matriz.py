matriz = [[0,0,0,0],
          [0,0,0,0],
          [0,0,0,0],
          [0,0,0,0]]

for i in range (len(matriz)):
    for j in range(len(matriz)):
        matriz[i][j] = int(input(f"informe o elemento na posição [{i}][{j}]"))
    