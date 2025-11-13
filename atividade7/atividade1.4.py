sexo  = str(input("digite o valor de sexo"))
altura = float(input("digite o valor de altura"))
if sexo== "M":
    if altura >= 1.70:
        print("apta")
else:
    print("inápta")


if sexo == "F":
    if altura >= 1.60:
        print("apta")
else:
    print("inápta")