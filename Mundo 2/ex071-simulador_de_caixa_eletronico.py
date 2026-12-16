# Exercício 071 - Simulador de Caixa Eletrônico
# Crie um programa que simule o funcionamento de um caixa eletrônico. No início, pergunte ao usuário qual será o valor a ser sacado (número inteiro) e o programa vai informar quantas cédulas de cada valor serão entregues.
# Considere que o caixa possui cédulas de R$50, R$20, R$10 e R$1.

print('=' * 30)
print(f"{'NUBANK':^30}")
print('=' * 30)

valor = int(input('Quanto você quer sacar? R$'))
print(' ')

total = valor
ced = 50
totCed = 0

while True:
	if total >= ced:
		total = total - ced
		totCed = totCed + 1
	else:
		if totCed > 0:
			print(f'Total de {totCed} cédulas de R${ced}')
		if ced == 50:
			ced = 20
		elif ced == 20:
			ced = 10
		elif ced == 10:
			ced = 1
		totCed = 0
		if total == 0:
			break
			
print('=' * 30)
print(f"{'VOLTE SEMPRE AO NUBANK.':^30}")
print('=' * 30)
