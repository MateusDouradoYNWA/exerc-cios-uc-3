matriz = [[1200, 1500, 1000],  
          [2100, 1900, 2500],  
          [900, 1400, 1100]] 
venda_total = 0
venda_b = 0
for i in range(len(matriz)):
    for j in range(len(matriz)):
        venda_total += matriz [i] [j]
        if i == 1:
         venda_b += matriz [i] [j]   
print(f"{venda_total}, venda total")
print(f"{venda_b},venda total do vendedor b")


