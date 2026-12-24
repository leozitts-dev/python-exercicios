# Exercício 095 - Aprimorando os Dicionários
# Aprimore o EXERCÍCIO 93 para que ele funcione com vários jogadores, incluindo um sistema de visualização de detalhes do aproveitamento de cada jogador.

dados = {}
Gols = []
time = []

while True:
	dados.clear()
	dados['Nome'] = str(input('Nome do Jogador: '))
	dados['Partidas'] = int(input(f'Quantas partidas {dados["Nome"]} jogou? '))
	for i in range(dados['Partidas']):
		Gols.append(int(input(f'Quantidade de Gols na {i + 1}ª Partida: ')))

	dados['Gols'] = Gols[:]
	dados['Total de Gols'] = sum(Gols)
	time.append(dados.copy())
	Gols.clear()
	
	print('')
	op = str(input('Quer continuar? [S/N]: ')).strip().upper()
	while op not in 'SN':
		print('Opção inválida!')
		print('')
		op = str(input('Quer continuar? [S/N]: ')).strip().upper()
	if op == 'N':
		break
	print('-' * 40)

#print('-' * 35)
#print(dados)
#print('-' * 35)
#for k, v in dados.items():
#	print(f'{k}: {v}')

print('=-' * 20)
print('')
print(f'   {"Cod":^5}  {"Nome":<12}{"Jogos":^8}{"Gols":^6}')
print('   ' + '-' * 33)
for k, v in enumerate(time):
	print(f'   {k + 1:^5}  {v["Nome"]:<12}{v["Partidas"]:^8}{v["Total de Gols"]:^6}')
print('   ' + '-' * 33)
print('')

while True:
	busca = int(input('Analisar qual jogador? (0 para sair): '))
	if busca < 0 or busca > len(time):
		print('')
		print(f'ERRO! Não existe um jogador com o código {busca}')
		print('-' * 40)
		continue
	if busca == 0:
		break
	else:
		print('')
		print(f'Levantamento do Jogador {time[busca - 1]["Nome"].upper()}:')
		for i, g in enumerate(time[busca - 1]['Gols']):
			print(f'{time[busca - 1]["Nome"]} no jogo {i + 1} fez {g} Gol(s).')
	print('-' * 40)
print('')
print(f'{">>> VOLTE SEMPRE! <<<":^40}')
