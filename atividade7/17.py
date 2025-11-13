idade =int(input("digite o valor de idade"))
tipodeusuário = str(input("digite o valor de tipodeusuário"))
situaçãodepagamento =str(input("digite o valor de situaçãodepagamento"))

if tipodeusuário=="sócio" and situaçãodepagamento == "em dia"  or tipodeusuário=="visitante" and idade >60:
    print("acesso liberado")
elif tipodeusuário == "sócio" and situaçãodepagamento == "atrasado" or tipodeusuário=="visitante" and idade >18 and idade <60:
    print("acesso restrito")
else:
    print("acesso negado")
