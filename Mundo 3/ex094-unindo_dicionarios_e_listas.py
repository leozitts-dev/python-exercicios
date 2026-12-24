# Exercício 094 - Unindo Dicionários e Listas
# Crie um programa que leia nome, sexo e idade de várias pessoas, guardando os dados de cada pessoa em um dicionário e todos os dicionários em uma lista. No final, mostre:
# A) Quantas pessoas foram cadastradas
# B) A média de idade do grupo
# C) Uma lista com todas as mulheres
# D) Uma lista com todas as pessoas com idade acima da média

dados = {}
lista = []
mulheres = []
soma = 0
media = 0

while True:
	dados['Nome'] = str(input('Nome: '))
	dados['Idade'] = int(input('Idade: '))
	soma = soma + dados['Idade']
	dados['Sexo'] = str(input('Sexo [M/F]: ')).strip().upper()[0]
	while dados['Sexo'] not in 'MF':
		print('Opção inválida!')
		dados['Sexo'] = str(input('Sexo [M/F]: ')).strip().upper()[0]
	if dados['Sexo'] == 'F':
		mulheres.append(dados['Nome'])
		
	lista.append(dados.copy())
	
	op = str(input('Quer continuar? [S/N]: ')).strip().upper()
	while op not in 'SN':
		print('Opcão inválida!')
		op = str(input('Quer continuar? [S/N]: ')).strip().upper()
	if op == 'N':
		break
	print('-' * 30)

media = soma / len(lista)

print('-' * 30)
print(f'Foram cadastradas {len(lista)} pessoas.')
print('')
print(f'A média de idade das pessoas é {media:.0f} anos.')
print('')
if len(mulheres) > 0:
	print(f'As mulheres cadastradas foram:\n{", ".join(mulheres)}')
else:
	print('Não foi cadastrada nenhuma mulher.')
print('')
achou = False
for i in lista:
	if i['Idade'] > media:
		if not achou:
			print('As pessoas com idade acima da média são:')
		print(f'- {i["Nome"]} | Idade: {i["Idade"]}')
		achou = True
if not achou:
	print('Não foi encontrado ninguém com idade acima da média cadastrada.')
