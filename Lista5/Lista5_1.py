frase = input("Digite uma frase: ")

contador = {}

for ch in frase:
    if ch in contador:
        contador[ch] += 1
    else:
        contador[ch] = 1

print("Contagem de caracteres:")
for caractere, quantidade in contador.items():
    print(f"'{caractere}': {quantidade}")
