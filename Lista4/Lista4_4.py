vetor = []
par = []
impar = []

for i in range(20):
    vetor.append(int(input()))
    if vetor[i] % 2 == 0:
        par.append(vetor[i])
    else:
        impar.append(vetor[i])

print(vetor)
print(par)
print(impar)
