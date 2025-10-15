salario = float(input('Digite o salário atual: '))
aumento = float(input('Digite a porcentagem do aumento: '))/100 + 1

novosalario = salario
novosalario *= aumento
print(f'O novo salário é de R${novosalario}, R${novosalario - salario} a mais que o anterior')
