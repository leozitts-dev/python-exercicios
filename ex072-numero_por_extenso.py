# Exercício 072 - Número por Extenso
# Crie um programa que tenha uma tupla totalmente preenchida com uma contagem por extenso, de zero até vinte. Seu programa deverá ler um número pelo teclado (entre 0 e 20) e mostrá-lo por extenso.

from time import sleep

extenso = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze', 'catorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove', 'vinte')
resp = 'S'.strip().upper()

while True:
	while True:
		n = int(input('Digite um número entre 0 e 20: '))
		if n >= 0 and n <= 20:
			break
		else:
			print('=' * 34)
			print('Você digitou um número inválido!')

	print('=' * 34)
	print(f'Você digitou o número {extenso[n]}.')
	resp = str(input('Quer continuar? [S/N]: ')).strip().upper()[0]
	while resp !=  'S' and resp != 'N':
		print('Opção inválida!')
		resp = str(input('Quer continuar? [S/N]: ')).strip().upper()[0]
	if resp == 'N':
		print('Encerrando...')
		sleep(1)
		print('Programa finalizado.')
		break
