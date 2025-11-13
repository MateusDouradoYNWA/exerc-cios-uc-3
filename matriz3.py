coluna = int(input("digite o valor de coluna"))
linha = int(input("digite o valor de linha"))
matriz = []
linha_inteira = []
for i in range(linha):
    for j in range(coluna):
        valor = int(input(f"digite o valor para {i} e {j}"))
        linha_inteira.append(valor)

    matriz.append(linha_inteira)
    linha_inteira = []
print(matriz)



