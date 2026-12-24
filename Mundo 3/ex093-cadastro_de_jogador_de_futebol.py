# Exercício 093 - Cadastro de Jogador de Futebol
# Crie um programa que gerencie o aproveitamento de um jogador de futebol. O programa vai ler o nome do jogador e quantas partidas ele jogou. Depois vai ler a quantidade de gols feitos em cada partida. No final, tudo isso será guardado em um dicionário, incluindo o total de gols feitos durante o campeonato.

dados = {}
Gols = []

dados['Nome'] = str(input('Nome do Jogador: '))
dados['Partidas'] = int(input(f'Quantas partidas {dados["Nome"]} jogou? '))

for i in range(dados['Partidas']):
	Gols.append(int(input(f'Quantidade de Gols na {i + 1}ª Partida: ')))

dados['Gols'] = Gols
dados['Total de Gols'] = sum(Gols)

#print('-' * 35)
#print(dados)
#print('-' * 35)
#for k, v in dados.items():
#	print(f'{k}: {v}')

print('-' * 35)
print(f'O jogador {dados["Nome"]} jogou {dados["Partidas"]} Partidas.')
print('')
for i, g in enumerate(dados['Gols']):
	if g == 0:
		print(f'=> Na {i + 1}ª Partida, não fez nenhum Gol.')
	else:
		print(f'=> Na {i + 1}ª Partida, fez {g} Gol(s).')
print('')
if dados["Total de Gols"] == 0:
	print('Que cara ruim!\nNão fez nenhum Gol no campeonato!')
else:
	print(f'Foi um total de {dados["Total de Gols"]} Gol(s).')
