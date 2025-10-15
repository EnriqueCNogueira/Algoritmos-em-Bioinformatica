def SomaR(x):
    if x == 0:
        return 0
    else:
        return x + SomaR(x - 1)
    
x = int(input())
print(SomaR(x))