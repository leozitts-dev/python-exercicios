# Exercício 091 - Jogo de Dados em Python
# Crie um programa onde 4 jogadores joguem um dado e tenham resultados aleatórios. Guarde esses resultados em um dicionário em Python. No final, coloque esse dicionário em ordem, sabendo que o vencedor tirou o maior número no dado.

from random import randint
from time import sleep
from operator import itemgetter

dado = {}

for i in range(1, 5):
	dado[f'Jogador {i}'] = randint(1, 6)
	
print('Os jogadores estão jogando os dados...')
print('')

for k, v in dado.items():
	print(f'{k} tirou dado {v}')
	sleep(1)

ranking = sorted(dado.items(), key=itemgetter(1), reverse=True)

print('')
print(f'{"RANKING DOS JOGADORES":^30}')
print('')

for i, v in enumerate(ranking):
	print(f'{i + 1}º lugar: {v[0]} com dado {v[1]}')
	sleep(1)
