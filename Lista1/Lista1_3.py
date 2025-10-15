dias = int(input('Digite a quantidade de dias: '))
horas = int(input('Digite a quantidade de horas: '))
minutos = int(input('Digite a quantidade de minutos: '))
segundos = int(input('Digite a quantidade de segundos: '))

segundos += (dias*24*60*60) + (horas*60*60) + (minutos*60)

print(f'O tempo dado equivale a {segundos} segundos')