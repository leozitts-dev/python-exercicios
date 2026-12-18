# Exercício 076 - Lista de Preços com Tupla
# Crie um programa que tenha uma tupla única com nomes de produtos e seus respectivos preços, na sequência. No final, mostre uma listagem de preços, organizando os dados em forma tabular.

lista = ('Lápis', 1.75, 'Borracha', 2, 'Caderno', 15.90, 'Estojo', 25, 'Transferidor', 4.75, 'Compasso', 9.99, 'Mochila', 120.35, 'Canetas', 22.90, 'Livro', 34.90)

print('-' * 40)
print(f'{"LISTAGEM DE PREÇOS":^40}')
print('-' * 40)

for i in range(0, len(lista)):
	if i % 2 == 0:
		print(f'{lista[i]:.<30}', end='')
	else:
		print(f'R${lista[i]:>7.2f}')
		
print('-' * 40)
	