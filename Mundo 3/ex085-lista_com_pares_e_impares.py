# Exercício 085 - Listas com pares e ímpares
# Crie um programa onde o usuário possa digitar sete valores numéricos e cadastre-os em uma lista única que mantenha separados os valores pares e ímpares. No final, mostre os valores pares e ímpares em ordem crescente.

numeros = [[], []]
valor = 0

for i in range(1, 8):
	valor = int(input(f'Digite o {i}º valor: '))
	if valor % 2 == 0:
		numeros[0].append(valor)
	else:
		numeros[1].append(valor)

print('-' * 30)
print(f'Os valores PARES digitados foram:\n{sorted(numeros[0])}')
print(f'Os valores ÍMPARES digitados foram:\n{sorted(numeros[1])}')
