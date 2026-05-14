temperaturas = [
    [28, 31, 34, 33],
    [25, 27, 29, 28],
    [32, 35, 36, 34],
    [24, 26, 25, 27]]
crítico = 0
contagem = 0
número = 0
média = 1
record = 0
alvo = 0
for i in range(len(temperaturas)):
    número += 1
    crítico = 0
    contagem = 0
    média = 1
    for j in range(len(temperaturas[i])):
        contagem += 1
        if temperaturas [i] [j] >= 33:
            crítico += 1
            if crítico > record:
                record = crítico
                alvo = número
        média += temperaturas [i] [j]

    print("Sala ", número)
    print("Média: ", média / 4)
    print("Registros Críticos: ", crítico)
    print()
print("Sala com maior risco: ", alvo)


