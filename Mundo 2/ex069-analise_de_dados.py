# Exercício 069 - Análise de dados do grupo
# Crie um programa que leia a idade e o sexo de várias pessoas. A cada pessoa cadastrada, o programa deverá perguntar se o usuário quer ou não continuar. No final, mostre:
# A) Quantas pessoas têm mais de 18 anos.
# B) Quantos homens foram cadastrados.
# C) Quantas mulheres têm menos de 20 anos.

homens = 0
mais18 = 0
menos20 = 0
cont = 1
op = ' '

print('CADASTRO DE PESSOAS')

while True:
	print('-' * 15)
	print(f'{cont}ª Pessoa:')
	print('-' * 15)
	while True:
		try:
			idade = int(input('Idade: '))
			if 0 <= idade <= 120:
				break
			else:
				print('Idade inválida! Digite entre 0 e 120.')
		except ValueError:
			print('Idade inválida! Digite apenas números.')
	sexo = str(input('Sexo [M/F]:')).strip().upper()
	while sexo != 'M' and sexo != 'F':
		sexo = str(input('Opção de Sexo inválida! Tente novamente.\nDigite o Sexo correspondente [M/F]: : ')).strip().upper()
	if sexo == 'M':
		homens = homens + 1
	if sexo == 'F' and idade < 20:
		menos20 = menos20 + 1
	if idade > 18:
		mais18 = mais18 + 1
	cont = cont + 1
	print('-' * 15)
	op = str(input('Quer cadastrar mais pessoas? [S/N]: ')).strip().upper()
	while op != 'S' and op != 'N':
		print('Opção inválida! Digite SIM [S] ou NÃO [N]')
		op = str(input('Quer cadastrar mais pessoas? [S/N]: ')).strip().upper()[0]
	if op == 'N':
		break

print('-' * 40)
print(f'Você cadastrou {cont - 1} pessoas.')
if homens != 0:
	print(f'Há {homens} Homem(ns) no grupo.')
else:
	print('Não há homens no grupo.')

if mais18 != 0:
	print(f'{mais18} pessoas tem mais de 18 anos.')
else:
	print('Nenhuma pessoa tem mais de 18 anos.')
	
if menos20 != 0:
	print(f'{menos20} Mulher(es) tem menos de 20 anos.')
else:
	print('Nenhuma mulher tem menos de 20 anos.')
