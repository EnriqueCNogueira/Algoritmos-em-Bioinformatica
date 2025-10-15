t = [ -10, -8, 0, 1, 2, 5, -2, -4]
menor = maior = t[0]
soma = 0

for i in range(8):
    soma += t[i]
    if t[i] > maior:
        maior = t[i]
    if t[i] < menor:
        menor = t[i]

print(f"A temperatura média é: {soma/8}")
print(f"A temperatura mais alta é: {maior}")
print(f"A temperatura mais baixa é: {menor}")