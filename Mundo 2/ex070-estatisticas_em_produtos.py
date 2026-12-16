# Exercício 070 - Estatísticas em produtos
# Crie um programa que leia o nome e o preço de vários produtos. O programa deverá perguntar se o usuário vai continuar ou não. No final, mostre:
# A) Qual é o total gasto na compra.
# B) Quantos produtos custam mais de R$1000.
# C) Qual é o nome do produto mais barato.

print('=' * 30)
print(f"{'LOJA DO ZEZIM':^30}")
print('=' * 30)

cont = 1
soma = 0
mais1000 = 0
maisBarato = 0
barato = ' '

while True:
	print(f"{f'{cont}º PRODUTO':^30}")
	produto = str(input('Nome do Produto: '))
	valor = float(input('Preço: R$'))
	cont = cont + 1
	soma = soma + valor
	if valor > 1000:
		mais1000 = mais1000 + 1
	if cont == 1 or valor < maisBarato:
		maisBarato = valor
		barato = produto
	op = str(input('\nQuer continuar? [S/N]: ')).strip().upper()
	while op != 'S' and op != 'N':
		print('\nOpção inválida! Selecione SIM [S] ou NÃO [N]')
		op = str(input('Quer continuar? [S/N]: ')).strip().upper()[0]
	if op == 'N':
		break
	if op == 'S':
		print('=' * 30)

print('=' * 30)
print(f'Você comprou {cont - 1} Produtos.')
print(f'Sua compra ficou em R${soma:.2f}')
if mais1000 != 0:
	print(f'{mais1000} Produto(s) custa(m) mais de R$1000,00')
print(f"O Produto mais barato é {barato.upper()} que custa R${maisBarato:.2f}")
