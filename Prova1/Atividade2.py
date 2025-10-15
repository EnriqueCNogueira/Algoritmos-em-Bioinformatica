n = int(input("Número de pessoas a cadastrar: "))

lista = []
output = []

for i in range(n):
    dados = {}
    dados['nome'] = input(f"\nNome da pessoa {i+1}: ")
    dados['idade'] = int(input("Idade: "))
    dados['cidadede'] = input("Cidade: ")

    lista.append(dados)
    if dados['idade'] > 25:
        output.append(dados['nome'])

print(output)