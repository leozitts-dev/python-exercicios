# Exercício 081 - Extraindo dados de uma Lista
# Crie um programa que vai ler vários números e colocar em uma lista. Depois disso, mostre:
# A) Quantos números foram digitados.
# B) A lista de valores, ordenada de forma decrescente.
# C) Se o valor 5 foi digitado e está ou não na lista.

lista = []

while True:
	lista.append(int(input('Digite um número: ')))
	resp = str(input('Quer continuar? [S/N]: ')).strip().upper()[0]
	while resp not in 'SN':
		print('Opção inválida!')
		resp = str(input('Quer continuar? [S/N]: ')).strip().upper()[0]
	if resp == 'N':
		break
	print('-' * 30)

print('-' * 40)

print(f'Você digitou {len(lista)} números.')

decrescente = sorted(lista, reverse=True)
print(f'Em ordem decrescente: \n{decrescente}')
print(' ')

if 5 in decrescente:
    pos = decrescente.index(5) + 1
    print(f'O número 5 está na posição {pos} da lista.')
else:
    print('O número 5 não está na lista.')
