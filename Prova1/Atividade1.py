n = int(input("Número de pessoas a cadastrar: "))

pessoas = {}

for i in range(n):
    nome = input(f"\nNome da pessoa {i+1}: ")
    idade = int(input("Idade: "))
    glicemia = float(input("Glicemia: "))
    imc = float(input("IMC: "))

    if glicemia >= 126 or imc > 30:
        risco = 'Alto'
    elif glicemia >= 100 or imc >= 25:
        risco = 'Moderado'
    else:
        risco = 'Baixo'

    pessoas[f"Pessoa {i+1}"] = {
        'Nome': nome,
        'Idade': idade,
        'Glicemia': glicemia,
        'IMC': imc,
        'Risco': risco
    }

print("\nResultado:")
for chave in pessoas:
    print(f"\n{chave}:")
    for campo, valor in pessoas[chave].items():
        print(f"{campo}: {valor}")
