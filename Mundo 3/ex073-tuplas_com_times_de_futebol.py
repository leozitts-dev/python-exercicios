# Exercício 073 - Tuplas com times de Futebol
# Crie uma tupla preenchida com os 20 primeiros colocados da Tabela do Campeonato Brasileiro de Futebol, na ordem de colocação. Depois mostre:
# A) Os 5 primeiros times.
# B) Os últimos 4 colocados.
# C) Times em ordem alfabética.
# D) Em que posição está o time da Chapecoense.

times = ('Flamengo', 'Palmeiras', 'Cruzeiro', 'Fluminense', 'Bahia', 'Athletico-PR', 'Santos', 'Red Bull Bragantino', 'Vasco', 'Atlético-MG', 'São Paulo', 'Corinthians', 'Coritiba', 'Vitória', 'Mirassol', 'Grêmio', 'Botafogo', 'Internacional', 'Remo', 'Chapecoense')

primeiros = 1
ultimos = 17

print('=' * 35)
print(f'{"CAMPEONATO BRASILEIRO DE FUTEBOL":^35}')
print('=' * 35)

print('>>> Primeiros colocados da Tabela:')
for i in times[:5]:
	print(f'{primeiros} - {i}')
	primeiros = primeiros + 1
print('=' * 35)

print('>>> Zona de Rebaixamento:')
for i in times[-4:]:
	print(f'{ultimos} - {i}')
	ultimos = ultimos + 1
print('=' * 35)

print('>>> Times em Ordem Alfabética:')
print(' ')
print(', '.join(sorted(times)))
print('=' * 35)

print(f'A Chapecoense está na {times.index("Chapecoense") + 1}ª Posição.')
