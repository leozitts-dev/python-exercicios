# Exercício 080 - Lista ordenada sem o comando sort
# Crie um programa onde o usuário possa digitar cinco valores numéricos e cadastre-os em uma lista, já na posição correta de inserção (sem usar o sort()). No final, mostre a lista ordenada na tela.

lista = []

for i in range(1, 6):
	num = int(input(f'Digite o {i}º número: '))
	if i == 1 or num > lista[-1]:
		lista.append(num)
		print('Adicionado ao final da lista.')
	else:
		pos = 0
		while pos < len(lista):
			if num <= lista[pos]:
				lista.insert(pos, num)
				print(f'Adicionado na posição {pos+1} da lista.')
				
				break
			pos = pos + 1
	if i >=1 and i <= 4:
		print('-' * 30)

print('-' * 40)
print(f'Os números digitados foram {lista}')
