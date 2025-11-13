nota1 = float(input("digite o valor de nota1"))
nota2 = float(input("digite o valor de nota2"))
média = (nota1+nota2)/2
if média>=7:
    print("aprovado")
elif média>5 and média<6.9:
    print("recuperação")
else:
    print("reprovado") 

