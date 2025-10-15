def MaiorPalavra(palavras):
    tam = len(palavras)
    maior = palavras[0]
    for i in range (tam):
        if len(palavras[i]) > len(maior):
            maior = palavras[i]
    return maior

frase = input()
palavras = frase.split()

print (MaiorPalavra(palavras))