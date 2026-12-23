# Exercício 089 - Boletim com listas compostas
# Crie um programa que leia nome e duas notas de vários alunos e guarde tudo em uma lista composta. No final, mostre um boletim contendo a média de cada um e permita que o usuário possa mostrar as notas de cada aluno individualmente.

from time import sleep

ficha = []
while True:
	nome = str(input('Nome: '))
	nota1 = float(input('Nota 1: '))
	nota2 = float(input('Nota 2: '))
	media = (nota1 + nota2) / 2
	ficha.append([nome, [nota1, nota2], media])
	op = str(input('Quer continuar? [S/N]: ')).strip().upper()[0]
	while op not in 'SN':
		print('Opção inválida!')
		op = str(input('Quer continuar? [S/N]: ')).strip().upper()[0]
	if op == 'N':
		break
	print('-' * 30)

print('')
print(f'{"No.":<4} {"NOME":<10} {"MÉDIA":>8}')
print('-' * 26)

for i, a in enumerate(ficha):
	print(f'{i + 1:<4} {a[0]:<10} {a[2]:>8.1f}')
	print('')
while True:
	print('-' * 30)
	op = int(input('(0 para finalizar)\nMostrar notas de qual aluno? '))
	while op < 0 or op > len(ficha):
		print('')
		print('Opção inválida!')
		print('-' * 30)
		op = int(input('(0 para finalizar)\nMostrar notas de qual aluno? '))
	if op == 0:
		print('')
		print('FINALIZANDO...')
		break
	if op <= len(ficha):
		print('')
		print(f'Notas de {ficha[op - 1][0]} são {ficha[op - 1][1]}')
sleep(1)
print('VOLTE SEMPRE!')
