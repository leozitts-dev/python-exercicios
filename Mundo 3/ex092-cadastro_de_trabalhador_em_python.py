# Exercício 092 - Cadastro de Trabalhador em Python
# Crie um programa que leia nome, ano de nascimento e carteira de trabalho e cadastre-o (com idade) em um dicionário. Se por acaso a CTPS for diferente de ZERO, o dicionário receberá também o ano de contratação e o salário. Calcule e acrescente, além da idade, com quantos anos a pessoa vai se aposentar.

from datetime import date

cadastro = {}

cadastro['Nome'] = str(input('Nome: '))

nascimento = int(input('Data de nascimento: '))

cadastro['Idade'] = date.today().year - nascimento

cadastro['CTPS'] = int(input('Carteira de Trabalho: '))

if cadastro['CTPS'] != 0:
	cadastro['Contratação'] = int(input('Ano de contratação: '))
	while cadastro['Contratação'] < nascimento:
		print('Você nem tinha nascido ainda!')
		cadastro['Contratação'] = int(input('Ano de contratação: '))
	cadastro['Salário'] = float(input('Salário: R$'))
	cadastro['Aposentadoria'] = cadastro['Idade'] + ((cadastro['Contratação'] + 35) - date.today().year)

print('-' * 30)

#for k, v in cadastro.items():
#	print(f'{k}: {v}')

print(f'Nome: {cadastro["Nome"].upper()}')
print(f'Idade: {cadastro["Idade"]}')
if cadastro['CTPS'] != 0:
	print(f'Carteira de Trabalho: {cadastro["CTPS"]}')
	print(f'Ano de Contratação: {cadastro["Contratação"]}')
	print(f'Salário: R${cadastro["Salário"]:.2f}')
	print(f'Se aposenta com: {cadastro["Aposentadoria"]} anos.')
else:
	print('')
	print(f'{cadastro["Nome"].upper()} não tem Carteira de Trabalho.')
