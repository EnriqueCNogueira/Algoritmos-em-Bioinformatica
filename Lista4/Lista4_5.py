a = []
b = []
c = []

soma = 0
for i in range (4):
    a.append(int(input()))
    soma += a[i]
a.append(soma / 4)

soma = 0
for i in range (4):
    b.append(int(input()))
    soma += b[i]
b.append(soma / 4)

soma = 0
for i in range (4):
    c.append(int(input()))
    soma += c[i]
c.append(soma / 4)

print(a)
print(b)
print(c)