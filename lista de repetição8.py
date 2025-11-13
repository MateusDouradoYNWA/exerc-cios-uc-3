respostas =["a","c","b","d","a"]
gabarito =["a","d","b","d","c"]
acerto = 0
erro = 0
for i in range(len(respostas)):
    if respostas[i] == gabarito[i]:
        acerto = acerto+1
    else:
        erro = erro+1
print("o número de acerto é",acerto) 
print("o número de erros é",erro)
