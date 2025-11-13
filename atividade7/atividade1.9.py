L1= int(input("digite L1"))
L2= int(input("digite L2"))
L3= int(input("digite L3"))

if (L1+L2+L3) and (L1+L2+L3) and (L2+L3>L1):
    print("formam um triangulo")
    if L1==L2==L3:
        print("equilátero")
elif L1==L2 or L1==L3 or L2==L3:
    print("isosceles")
else:
    print("escaleno")
