def calculadora(*args):
    if args[2] == '/':
        return args[0] / args[1]
    elif args[2] == '*':
        return args[0] * args[1]
    elif args[2] == '+':
        return args[0] + args[1]
    elif args[2] == '-':
        return args[0] - args[1]
    
print(calculadora(2, 4, '*'))