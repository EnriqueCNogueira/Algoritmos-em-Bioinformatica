def multiplos(x, y):
    if x % y == 0 or y % x == 0:
        return True
    else:
        return False
    
print(multiplos(2, 4))