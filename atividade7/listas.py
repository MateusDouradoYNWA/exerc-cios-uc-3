frutas = ["uva","maçã","laranja"]
for iten in frutas:
    print(iten)

#ordenação
frutas.sort()
#inversão
frutas.reverse()
#adicionar
frutas.append("mamão")
#inserir
frutas.insert(27,"kiwi")
#index mostra a posição(indice do elemento)
frutas.index("kiwi")
#remover
frutas.remove("kiwi")
#remover o último elemento
frutas.pop()
#tamanho da lista
print(len(frutas))
