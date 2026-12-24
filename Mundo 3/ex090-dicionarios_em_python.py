# Exercício 090 - Dicionários em Python
# Faça um programa que leia nome e média de um aluno, guardando também a situação em um dicionário. No final, mostre o conteúdo da estrutura na tela.

aluno = {}

aluno['Nome'] = str(input('Nome do aluno: '))
aluno['Média'] = float(input('Média: '))

if aluno['Média'] >= 7.0:
	aluno['Situação'] = 'APROVADO'
elif aluno['Média'] < 7.0 and aluno['Média'] >= 5.0:
	aluno['Situação'] = 'RECUPERAÇÃO'
elif aluno['Média'] < 5.0:
	aluno['Situação'] = 'REPROVADO'

print('-' * 25)
for k, v in aluno.items():
	print(f'{k}: {v}')
