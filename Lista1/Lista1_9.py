dias = float(input('Digite quantos dias o carro foi alugado: '))
distancia = float(input('Digite a distância percorrida durante o aluguel (em km): '))
valor = (60 * dias) + (distancia * 0.15)

print(f'O aluguel por {dias} dias e {distancia}km rodados custa R${valor}')