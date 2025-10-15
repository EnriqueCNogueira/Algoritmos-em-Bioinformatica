nome = input('Digite seu nome: ')
altura = float(input('Digite sua altura(em cm): ')) / 100
peso = int(input('Digite seu peso(em kg): '))

IMC = peso / altura**2
print(f'{nome} tem {peso} kilos e altura de {altura} e portanto o IMC é de {IMC}')