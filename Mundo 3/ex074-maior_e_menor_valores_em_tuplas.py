# Exercício 074 - Maior e menor valores em Tuplas
# Crie um programa que vai gerar cinco números aleatórios e colocar em uma tupla. Depois disso, mostre a listagem de números gerados e também indique o menor e o maior valor que estão na tupla.

from random import randint

num = (randint(0,20), randint(0,20), randint(0,20), randint(0,20), randint(0,20))

print(f'Os números sorteados foram: ', end='')

for i in num:
	print(i, end=' ')

print(' ')
print(f'\nO maior número sorteado foi {max(num)}')
print(f'\nO menor número sorteado foi {min(num)}')
