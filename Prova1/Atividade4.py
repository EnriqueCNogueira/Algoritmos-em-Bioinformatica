import numpy as np
from scipy.special import factorial

def cos_taylor(x, termos=10):
    n = np.arange(termos)
    return np.sum(((-1)**n) * x**(2*n) / factorial(2*n), axis=0)

def sin_taylor(x, termos=10):
    n = np.arange(termos)
    return np.sum(((-1)**n) * x**(2*n+1) / factorial(2*n+1), axis=0)

def tan_taylor(x, termos=10):
    sen = sin_taylor(x, termos)
    cos = cos_taylor(x, termos)
    tg = sen / cos
    return sen, cos, tg
    
x = float(input("Digite o valor de x (em radianos): "))
termos = 30
    
sen, cos, tg = tan_taylor(x, termos)
print(f"\nSen(x) ≈ {sen}")
print(f"Cos(x) ≈ {cos}")
print(f"Tg(x)  ≈ {tg}")
