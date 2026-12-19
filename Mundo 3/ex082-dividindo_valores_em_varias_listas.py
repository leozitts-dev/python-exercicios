# Exercício 082 - Dividindo valores em várias listas
# Crie um programa que vai ler vários números e colocar em uma lista. Depois disso, crie duas listas extras que vão conter apenas os valores pares e os valores ímpares digitados, respectivamente. Ao final, mostre o conteúdo das três listas geradas.

numeros = []
pares = []
impares = []

while True:
	num = int(input('Digite um número: '))
	numeros.append(num)
	resp = str(input('Quer continuar? [S/N]: ')).strip().upper()[0]
	while resp not in 'SN':
		print('Opção inválida!')
		resp = str(input('Quer continuar? [S/N]: ')).strip().upper()[0]
	if resp == 'N':
		break
	print('-' * 30)
	if num % 2 == 0:
		pares.append(num)
	else:
		impares.append(num)
		
print('-' * 40)
print(f'Os números digitados foram:\n{sorted(numeros)}')
print(f'Os PARES são:\n{sorted(pares)}')
print(f'Os ÍMPARES são:\n{sorted(impares)}')
