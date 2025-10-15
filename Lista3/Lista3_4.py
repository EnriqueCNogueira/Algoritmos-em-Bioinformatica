fibo1 = 1
fibo2 = 1

for i in range(2, 10):
    aux = fibo1
    fibo1 = fibo2
    fibo2 += aux
    print(fibo2)