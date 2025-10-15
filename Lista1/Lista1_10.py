r1 = 1 / float(input('Digite o valor do resistor 1: '))
r2 = 1 / float(input('Digite o valor do resistor 2: '))
r3 = 1 / float(input('Digite o valor do resistor 3: '))
resistencia = 1 / (r1 + r2 + r3)

print(f'A resistencia combinada de três resistores paralelos vale: {resistencia}')