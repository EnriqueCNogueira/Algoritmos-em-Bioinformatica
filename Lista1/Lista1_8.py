distancia = float(input('Digite a distância do ponto inicial ao final(em km): '))
velocidade = float(input('Digite a velocidade média durante o trajeto(em km/h): '))
tempo = distancia / velocidade

print(f'{distancia}km a {velocidade}km/h demora {tempo} horas')