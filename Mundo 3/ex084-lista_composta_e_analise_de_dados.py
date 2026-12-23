# Exercício 084 - Lista composta e análise de dados
# Faça um programa que leia nome e peso de várias pessoas, guardando tudo em uma lista. No final, mostre:
# A) Quantas pessoas foram cadastradas.
# B) Uma listagem com as pessoas mais pesadas.
# C) Uma listagem com as pessoas mais leves.

dados = []
lista = []
maior = 0
menor = 0

while True:
	dados.append(str(input('Nome: ')))
	dados.append(float(input('Peso(kg): ')))
	if len(lista) == 0:
		maior = dados[1]
		menor = dados[1]
	else:
		if dados[1] > maior:
			maior = dados[1]
		if dados[1] < menor:
			menor = dados[1]
	lista.append(dados[:])
	dados.clear()
	op = str(input('Quer continuar? [S/N]: ')).strip().upper()[0]
	while op not in 'SN':
		print('Opção inválida!')
		op = str(input('Quer continuar? [S/N]: ')).strip().upper()[0]
	if op == 'N':
		break
	print('-' * 30)
			
print('-' * 30)
print(f'Ao todo, foram cadastradas {len(lista)} pessoas.')

print('')
print(f'O maior peso foi de {maior}kg.\nPeso de ', end='')
for i in lista:
	if i[1] == maior:
		print(f'[{i[0]}]', end=' ')

print('')
print(f'\nO menor peso foi de {menor}kg.\nPeso de ', end='')
for i in lista:
	if i[1] == menor:
		print(f'[{i[0]}]', end=' ')
print('')
