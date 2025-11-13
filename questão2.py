
nivel_acesso = str(input("Digite seu nível de acesso: "))
pontuacao = float(input("Digite sua pontuação: "))


if nivel_acesso == "Administrador" or nivel_acesso == "Premium":
    if pontuacao > 750:
        print("Acesso Liberado. Bem-vindo")
    else:
        print("Acesso Negado: Pontuação insuficiente.")
else:
    print("Acesso Negado: Nível de acesso não autorizado.")

