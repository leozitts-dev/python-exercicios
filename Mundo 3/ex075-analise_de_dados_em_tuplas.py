# Exercício 075 - Análise de dados em uma Tupla
# Desenvolva um programa que leia quatro valores pelo teclado e guarde-os em uma tupla. No final, mostre:
# A) Quantas vezes apareceu o valor 9.
# B) Em que posição foi digitado o primeiro valor 3.
# C) Quais foram os números pares.

num = (int(input('Digite o 1⁰ número: ')), int(input('Digite o 2⁰ número: ')), int(input('Digite o 3⁰ número: ')), int(input('Digite o 4⁰ número: ')))

print(f'\nVocê digitou os números {num}')
print('-' * 40)

print(f'O número 9 apareceu {num.count(9)} vez(es)')

if 3 in num:
	print(f'O número 3 apareceu na {num.index(3) + 1}ª posição')
else:
	print('O número 3 não foi digitado')
	
print('Os números pares digitados foram:', end=' ')
for i in num:
	if i % 2 == 0:
		print(i, end='  ')
print(' ')
