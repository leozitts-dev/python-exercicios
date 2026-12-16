# Exercício 067 - Tabuada V3.0
# Faça um programa que mostre a tabuada de vários números, um de cada vez, para cada valor digitado pelo usuário. O programa será interrompido quando o número solicitado for negativo.

while True:
	n = int(input('Qual número você quer verificar a tabuada?\nSua resposta: '))
	
	if n < 0:
		print('-' * 15)
		print('Programa Encerrado. Volte Sempre!')
		break

	print('-' * 15)

	for i in range(1,11):
		print(f'{n} x {i:2} = {n * i}')

	print('-' * 15)
