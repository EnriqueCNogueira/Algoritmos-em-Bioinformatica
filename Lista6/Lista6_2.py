def maxnum (*val):
    maior = val[0]
    for i in range(len(val)):
        if val[i] > maior:
            maior = val[i]
    return maior




print(maxnum(1, 2, 3, 4, 5, 6))
