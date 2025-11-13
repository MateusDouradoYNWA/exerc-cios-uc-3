tabuleiro_secreto = []
i = 0
while i < 10:
    linha = []
    j = 0
    while j < 10:
        linha.append('~')
        j = j + 1
    tabuleiro_secreto.append(linha)
    i = i + 1
frota = [5, 4, 3, 3, 2]
tentativas = 30
total_celulas_navio = 0
for tamanho in frota:
    total_celulas_navio = total_celulas_navio + tamanho
acertos = 0
k = 0
while k < 5:
    tabuleiro_secreto[0][k] = 'S'
    k = k + 1
k = 0
while k < 4:
    tabuleiro_secreto[2][k] = 'S'
    k = k + 1
k = 0
while k < 3:
    tabuleiro_secreto[4][k] = 'S'
    k = k + 1
k = 0
while k < 3:
    tabuleiro_secreto[6][k] = 'S'
    k = k + 1
k = 0
while k < 2:
    tabuleiro_secreto[8][k] = 'S'
    k = k + 1
 
while tentativas > 0 and acertos < total_celulas_navio:
    print("\n=== BATALHA NAVAL ===")
    print("Tentativas restantes:", tentativas)
    print("Acertos:", acertos, "/", total_celulas_navio)
    print()
    print("  0 1 2 3 4 5 6 7 8 9")
    i = 0
    while i < 10:
        print(i, end=" ")
        j = 0
        while j < 10:
            celula = tabuleiro_secreto[i][j]
            if celula == 'S':
                print("~", end=" ")
            else:
                print(celula, end=" ")
            j = j + 1
        print()
        i = i + 1
    linha_tiro = int(input("\nDigite a linha (0-9): "))
    coluna_tiro = int(input("Digite a coluna (0-9): "))
    if linha_tiro < 0 or linha_tiro > 9 or coluna_tiro < 0 or coluna_tiro > 9:
        print("⚠️ Coordenadas fora do tabuleiro!")
    else:
        celula = tabuleiro_secreto[linha_tiro][coluna_tiro]
 
        if celula == 'S':
            print("💥 Acertou um navio!")
            tabuleiro_secreto[linha_tiro][coluna_tiro] = 'X'
            acertos = acertos + 1
        elif celula == '~':
            print("🌊 Acertou a água!")
            tabuleiro_secreto[linha_tiro][coluna_tiro] = 'O'
        elif celula == 'X' or celula == 'O':
            print("⚠️ Você já atirou aqui!")
        else:
            print("Erro inesperado de célula!")
 
        tentativas = tentativas - 1
 
if acertos == total_celulas_navio:
    print("\n🎉 Parabéns! Você afundou toda a frota inimiga!")
else:
    print("\n💀 Fim de jogo! Suas tentativas acabaram!")
    print("Os navios estavam nas seguintes posições:")
 
    print("  0 1 2 3 4 5 6 7 8 9")
    i = 0
    while i < 10:
        print(i, end=" ")
        j = 0
        while j < 10:
            print(tabuleiro_secreto[i][j], end=" ")
            j = j + 1
        print()
        i = i + 1
 
                    