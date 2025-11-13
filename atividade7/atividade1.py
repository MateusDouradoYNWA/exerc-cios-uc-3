idade = float(input("digite o valor de idade"))
if idade>=18 and idade<69:
    print("obrigado a votar")
elif idade >15 and idade <18 or idade>70:
    print("voto é opcional")
else:
    print("não pode votar")

