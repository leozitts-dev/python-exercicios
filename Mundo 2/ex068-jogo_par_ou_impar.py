# Exercício 068 - Jogo do Par ou Ímpar
# Faça um programa que jogue par ou ímpar com o computador. O jogo só será interrompido quando o jogador PERDER, mostrando o total de vitórias consecutivas que ele conquistou no final do jogo.

from random import randint

vitorias = 0

print('=' * 30)
print(f"{'PAR OU IMPAR':^30}")
print('=' * 30)

while True:
	computador = randint(0, 11)
	jogador = int(input('Digite um número: '))
	while jogador not in range(0, 11):
		print('Opção inválida!')
		n = int(input('Digite um número entre 0 e 10: '))
		
	op = str(input('Você quer PAR ou ÍMPAR? [P/I]: ')).strip().upper()[0]
	while op not in 'P' and op not in 'I':
		print('Opção inválida!')
		op = str(input('Escolha PAR [P] ou ÍMPAR [I]: ')).strip().upper()[0]
		
	if op == 'P':
		soma = computador + jogador
		if soma % 2 == 0:
			print('Parabéns! Você VENCEU!')
			print(f'Você digitou o número {jogador}\nEu pensei no número {computador}\nA soma entre eles é igual a {soma} que é PAR.')
			print('Vamos jogar de novo...')
			print('=' * 30)
			vitorias = vitorias + 1
		else:
			print('Você PERDEU!')
			print(f'Você digitou o número {jogador}\nEu pensei no número {computador}\nA soma entre eles é igual a {soma} que é ÍMPAR.')
			print('=' * 30)
			break
	elif op == 'I':
		soma = computador + jogador
		if soma % 2 != 0:
			print('Parabéns! Você VENCEU!')
			print(f'Você digitou o número {jogador}\nEu pensei no número {computador}\nA soma entre eles é igual a {soma} que é ÍMPAR.')
			print('Vamos jogar de novo...')
			print('=' *30)
			vitorias = vitorias + 1
		else:
			print('Você PERDEU!')
			print(f'Você digitou o número {jogador}\nEu pensei no número {computador}\nA soma entre eles é igual a {soma} que é PAR.')
			print('=' * 30)
			break
print('Fim de jogo.')
print(f'Você venceu {vitorias} vez(es).')
