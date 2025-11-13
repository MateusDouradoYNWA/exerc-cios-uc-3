idade = float(input("digite o valor de idade"))
if idade<=12:
    print("criança",idade)
elif idade>=13 and idade<18:
    print("adolecente",idade)
    if idade>=18 and idade>25:
        print("adulto jovem",idade)
        if idade>= 26 and idade<59:
            print("adulto pleno",idade)
            if idade>=60:
                print("idoso",idade)
                
