# Exercício 079 - Valores únicos em uma Lista
# Crie um programa onde o usuário possa digitar vários valores numéricos e cadastre-os em uma lista. Caso o número já exista lá dentro, ele não será adicionado. No final, serão exibidos todos os valores únicos digitados, em ordem crescente.

lista = []

while True:
	num = int(input('Digite um número: '))
	if num in lista:
		print('Número duplicado! Não adicionado.')
	else:
		lista.append(num)
		print(f'Número {num} adicionado.')
		resp = str(input('Quer continuar? [S/N]: ')).strip().upper()[0]
		while resp not in 'SN':
			print('Opçao inválida!')
			resp = str(input('Quer continuar? [S/N]: ')).strip().upper()[0]
			continue
		if resp == 'N':
			break
		print('-' * 30)

print('-' * 40)
print(f'Você digitou os números {sorted(lista)}')
