a = []
b = []
c = []

for i in range(5):
    a.append(int(input()))

for i in range(5):
    b.append(int(input()))

for i in range(10):
    if i < 5:
        c.append(a[i])
    if i >= 5:
        c.append(b[i-5])

for i in range (10):
    print(c[i])

