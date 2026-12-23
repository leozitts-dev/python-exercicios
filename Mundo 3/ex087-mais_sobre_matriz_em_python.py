# Exercício 087 - Mais sobre Matriz em Python
# Aprimore o desafio anterior, mostrando no final:
# A) A soma de todos os valores pares digitados.
# B) A soma dos valores da terceira coluna.
# C) O maior valor da segunda linha.

matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
par = 0
maior = 0
coluna3 = 0

for l in range(0, 3):
	for c in range(0, 3):
		matriz[l][c] = int(input(f'Digite um valor para [{l + 1} {c + 1}]: '))

print('-' * 30)

for l in range(0, 3):
	for c in range(0, 3):
		print(f'[{matriz[l][c]:^5}]', end=' ')
		if matriz[l][c] % 2 == 0:
			par = par + matriz[l][c]
	print()

print('-' * 30)

print(f'A soma dos valores PARES é {par}')

for l in range(0, 3):
	coluna3 = coluna3 + matriz[l][2]
print(f'A soma dos valores da TERCEIRA COLUNA é {coluna3}')
	
for c in range(0, 3):
	if c == 0 or matriz[1][c] > maior:
		maior = matriz[1][c]
print(f'O maior valor da SEGUNDA LINHA é {maior}')
