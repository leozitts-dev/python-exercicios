# Exercício 078 - Maior e Menor valores na Lista
# Faça um programa que leia 5 valores numéricos e guarde-os em uma lista. No final, mostre qual foi o maior e o menor valor digitado e as suas respectivas posições na lista.

lista = []

for n in range(1, 6):
	lista.append(int(input(f'Digite o {n}º número: ')))
	
print('-' * 40)
print(f'Você digitou os números {lista}')
print(' ')

print(f'O maior número digitado foi {max(lista)} \nNa(s) posição(ões)', end=' ')
for i, n in enumerate(lista):
	if n == max(lista):
		print(i+1, end='... ')
print(' ')

print(f'O menor número digitado foi {min(lista)} \nNa(s) posição(ões)', end=' ')
for i, n in enumerate(lista):
	if n == min(lista):
		print(i+1, end='... ')
print(' ')
