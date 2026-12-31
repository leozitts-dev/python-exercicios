# Exercício 088 - Palpites para a Mega Sena
# Faça um programa que ajude um jogador da MEGA SENA a criar palpites. O programa vai perguntar quantos jogos serão gerados e vai sortear 6 números entre 1 e 60 para cada jogo, cadastrando tudo em uma lista composta.

from random import randint
from time import sleep

lista = []
jogos = []

print('-' * 40)
print(f'{"JOGOS NA MEGA SENA":^40}')
print('-' * 40)

quant = int(input('Quantos jogos você quer sortear?  '))
total = 1

while total <= quant:
	cont = 0
	while True:
		num = randint(1, 60)
		if num not in lista:
			lista.append(num)
			cont = cont + 1
		if cont >= 6:
			break
	jogos.append(sorted(lista))
	lista.clear()
	total = total + 1

print('')
print('-' * 10, f'SORTEANDO {quant} JOGOS', '-' * 10)
print('')

for i, l in enumerate(jogos):
	print(f'Jogo {i + 1}: {l}')
	sleep(1)
	
print('')
print('-' * 15, 'BOA SORTE!', '-' * 15)
