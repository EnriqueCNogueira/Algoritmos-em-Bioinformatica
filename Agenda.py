ag = []
cont = {}



N = int(input("Digite o número de contatos: ")) 
print('')

for i in range(N):
    cont['nome'] = input(f"Digite o nome do contato {i+1}: ")
    cont['telefone'] = int(input(f"Digite o telefone do contato {i+1}: "))
    cont['cpf'] = int(input(f"Digite o cpf do contato {i+1}: "))
    ag.append(cont)
    print('')

print(f"Contatos cadastrados: {ag}")  
