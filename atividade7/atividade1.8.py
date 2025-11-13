saldo= 1500
valordosaque = int(input("digite o valor de valordosaque")) 
if valordosaque<=0:
    print("saque inválido")
elif saldo >= valordosaque:
    print("saque realizado")
else:
    print("saldo insuficiente")
